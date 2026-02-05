import os
import pdfplumber
import docx
from typing import Optional
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))
from utils.text_cleaner import TextCleaner

class ResumeParser:
    """Parse resume files (PDF, DOCX) and extract raw text"""
    
    def __init__(self):
        self.text_cleaner = TextCleaner()
    
    async def parse_file(self, file_path: str) -> str:
        """
        Parse a resume file and return extracted text
        
        Args:
            file_path: Path to the resume file
            
        Returns:
            Extracted text from the resume
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext == '.pdf':
            return await self._parse_pdf(file_path)
        elif file_ext == '.docx':
            return await self._parse_docx(file_path)
        elif file_ext == '.txt':
            return await self._parse_txt(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
    
    async def _parse_pdf(self, file_path: str) -> str:
        """Extract text from PDF file"""
        try:
            text_content = []
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append(page_text)
            
            full_text = '\n'.join(text_content)
            return self.text_cleaner.clean_text(full_text)
        
        except Exception as e:
            raise Exception(f"Error parsing PDF: {str(e)}")
    
    async def _parse_docx(self, file_path: str) -> str:
        """Extract text from DOCX file"""
        try:
            doc = docx.Document(file_path)
            text_content = []
            
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text_content.append(paragraph.text)
            
            # Also extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            text_content.append(cell.text)
            
            full_text = '\n'.join(text_content)
            return self.text_cleaner.clean_text(full_text)
        
        except Exception as e:
            raise Exception(f"Error parsing DOCX: {str(e)}")
    
    async def _parse_txt(self, file_path: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return self.text_cleaner.clean_text(content)
        
        except Exception as e:
            raise Exception(f"Error parsing TXT: {str(e)}")
