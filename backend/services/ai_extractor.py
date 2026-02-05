import os
import json
from typing import Dict, Any
from openai import OpenAI
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))
from models.resume_schema import ResumeData
from utils.text_cleaner import TextCleaner

class AIExtractor:
    """Extract structured data from resume text using OpenAI API"""
    
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is not set")
        
        self.client = OpenAI(api_key=api_key)
        self.text_cleaner = TextCleaner()
    
    async def extract_structured_data(self, resume_text: str) -> Dict[str, Any]:
        """
        Extract structured JSON data from resume text using OpenAI
        
        Args:
            resume_text: Raw text extracted from resume
            
        Returns:
            Structured resume data as dictionary
        """
        if not resume_text or not resume_text.strip():
            raise ValueError("Resume text is empty")
        
        # Clean the text
        cleaned_text = self.text_cleaner.clean_text(resume_text)
        
        # Create prompt for OpenAI
        prompt = self._create_extraction_prompt(cleaned_text)
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",  # Using gpt-4o-mini for cost efficiency
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert at extracting structured information from resumes. Always return valid JSON only, no additional text or markdown formatting."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            
            # Extract JSON from response
            json_str = response.choices[0].message.content.strip()
            
            # Remove markdown code blocks if present
            if json_str.startswith("```json"):
                json_str = json_str[7:]
            if json_str.startswith("```"):
                json_str = json_str[3:]
            if json_str.endswith("```"):
                json_str = json_str[:-3]
            json_str = json_str.strip()
            
            # Parse JSON
            structured_data = json.loads(json_str)
            
            # Validate and normalize the data
            return self._normalize_data(structured_data)
        
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse AI response as JSON: {str(e)}")
        except Exception as e:
            raise Exception(f"Error extracting data with AI: {str(e)}")
    
    def _create_extraction_prompt(self, resume_text: str) -> str:
        """Create the prompt for OpenAI extraction"""
        return f"""Extract structured information from the following resume text and return it as a JSON object.

Resume Text:
{resume_text}

Return a JSON object with the following structure (all fields are optional, use null if not found):
{{
  "contact": {{
    "name": "string or null",
    "email": "string or null",
    "phone": "string or null",
    "location": "string or null",
    "links": {{
      "linkedin": "url or null",
      "github": "url or null",
      "website": "url or null",
      "twitter": "url or null"
    }}
  }},
  "summary": "string or null",
  "skills": ["array of strings"],
  "education": [
    {{
      "degree": "string or null",
      "field": "string or null",
      "institution": "string or null",
      "location": "string or null",
      "start_date": "string or null",
      "end_date": "string or null",
      "gpa": "string or null",
      "description": "string or null"
    }}
  ],
  "experience": [
    {{
      "title": "string or null",
      "company": "string or null",
      "location": "string or null",
      "start_date": "string or null",
      "end_date": "string or null (use 'Present' for current positions)",
      "description": "string or null",
      "achievements": ["array of strings"]
    }}
  ],
  "projects": [
    {{
      "name": "string or null",
      "description": "string or null",
      "technologies": ["array of strings"],
      "url": "string or null",
      "github": "string or null",
      "start_date": "string or null",
      "end_date": "string or null"
    }}
  ],
  "certifications": [
    {{
      "name": "string or null",
      "issuer": "string or null",
      "date": "string or null",
      "credential_id": "string or null",
      "url": "string or null"
    }}
  ],
  "achievements": ["array of strings"]
}}

Important:
- Return ONLY valid JSON, no markdown, no code blocks, no additional text
- Handle missing fields gracefully (use null or empty arrays)
- Extract dates in a consistent format (YYYY-MM or YYYY)
- For skills, extract individual technologies and tools
- For links, extract URLs from the text
- Be thorough but accurate"""
    
    def _normalize_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize and validate extracted data"""
        # Ensure all required top-level keys exist
        normalized = {
            "contact": data.get("contact", {}),
            "summary": data.get("summary"),
            "skills": data.get("skills", []),
            "education": data.get("education", []),
            "experience": data.get("experience", []),
            "projects": data.get("projects", []),
            "certifications": data.get("certifications", []),
            "achievements": data.get("achievements", [])
        }
        
        # Ensure contact has links object
        if "links" not in normalized["contact"]:
            normalized["contact"]["links"] = {}
        
        # Clean up None values in lists
        normalized["skills"] = [s for s in normalized["skills"] if s]
        normalized["achievements"] = [a for a in normalized["achievements"] if a]
        
        # Remove None values from nested objects
        for edu in normalized["education"]:
            edu = {k: v for k, v in edu.items() if v is not None}
        
        for exp in normalized["experience"]:
            exp = {k: v for k, v in exp.items() if v is not None}
            if "achievements" in exp:
                exp["achievements"] = [a for a in exp["achievements"] if a]
        
        for proj in normalized["projects"]:
            proj = {k: v for k, v in proj.items() if v is not None}
            if "technologies" in proj:
                proj["technologies"] = [t for t in proj["technologies"] if t]
        
        for cert in normalized["certifications"]:
            cert = {k: v for k, v in cert.items() if v is not None}
        
        return normalized
