import re
from typing import List

class TextCleaner:
    """Utility class for cleaning and normalizing extracted text"""
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean extracted text by removing extra whitespace and normalizing
        """
        if not text:
            return ""
        
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters that might cause issues
        text = re.sub(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f-\x9f]', '', text)
        
        # Strip leading/trailing whitespace
        text = text.strip()
        
        return text
    
    @staticmethod
    def extract_email(text: str) -> List[str]:
        """Extract email addresses from text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        return list(set(emails))  # Remove duplicates
    
    @staticmethod
    def extract_phone(text: str) -> List[str]:
        """Extract phone numbers from text"""
        # Common phone patterns
        patterns = [
            r'\+?\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}',  # General format
            r'\+?\d{10,15}',  # Simple numeric
        ]
        
        phones = []
        for pattern in patterns:
            matches = re.findall(pattern, text)
            phones.extend(matches)
        
        return list(set(phones))  # Remove duplicates
    
    @staticmethod
    def extract_urls(text: str) -> List[str]:
        """Extract URLs from text"""
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        urls = re.findall(url_pattern, text)
        return list(set(urls))
    
    @staticmethod
    def normalize_whitespace(text: str) -> str:
        """Normalize whitespace in text"""
        if not text:
            return ""
        # Replace multiple spaces/newlines with single space
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    @staticmethod
    def split_into_sections(text: str) -> dict:
        """
        Attempt to split resume text into sections based on common headers
        """
        sections = {}
        current_section = "other"
        current_content = []
        
        # Common section headers
        section_keywords = {
            "summary": ["summary", "about", "profile", "objective"],
            "experience": ["experience", "work history", "employment", "career"],
            "education": ["education", "academic", "qualifications"],
            "skills": ["skills", "technical skills", "competencies"],
            "projects": ["projects", "portfolio", "work samples"],
            "certifications": ["certifications", "certificates", "credentials"],
            "achievements": ["achievements", "awards", "honors", "accomplishments"]
        }
        
        lines = text.split('\n')
        
        for line in lines:
            line_lower = line.lower().strip()
            line_clean = line.strip()
            
            if not line_clean:
                continue
            
            # Check if line is a section header
            is_header = False
            for section_name, keywords in section_keywords.items():
                if any(keyword in line_lower for keyword in keywords) and len(line_clean) < 50:
                    # Save previous section
                    if current_content:
                        sections[current_section] = '\n'.join(current_content)
                    # Start new section
                    current_section = section_name
                    current_content = []
                    is_header = True
                    break
            
            if not is_header:
                current_content.append(line_clean)
        
        # Save last section
        if current_content:
            sections[current_section] = '\n'.join(current_content)
        
        return sections
