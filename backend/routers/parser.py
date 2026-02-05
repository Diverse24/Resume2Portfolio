from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))
from services.resume_parser import ResumeParser
from services.ai_extractor import AIExtractor

router = APIRouter()

class ParseRequest(BaseModel):
    file_path: str
    use_ai: bool = True

class ExtractRequest(BaseModel):
    text: str

@router.post("/parse")
async def parse_resume(request: ParseRequest):
    """
    Parse a resume file and extract structured data
    """
    try:
        parser = ResumeParser()
        raw_data = await parser.parse_file(request.file_path)
        
        if request.use_ai:
            extractor = AIExtractor()
            structured_data = await extractor.extract_structured_data(raw_data)
        else:
            structured_data = raw_data
        
        return {
            "success": True,
            "data": structured_data
        }
    
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="File not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/extract")
async def extract_with_ai(request: ExtractRequest):
    """
    Extract structured data from raw text using AI
    """
    try:
        extractor = AIExtractor()
        structured_data = await extractor.extract_structured_data(request.text)
        
        return {
            "success": True,
            "data": structured_data
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
