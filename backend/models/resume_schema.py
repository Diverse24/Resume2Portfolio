from pydantic import BaseModel, EmailStr, HttpUrl
from typing import List, Optional, Dict, Any
from datetime import datetime

class ContactInfo(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    links: Optional[Dict[str, str]] = None  # e.g., {"linkedin": "url", "github": "url"}

class Education(BaseModel):
    degree: Optional[str] = None
    field: Optional[str] = None
    institution: Optional[str] = None
    location: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    gpa: Optional[str] = None
    description: Optional[str] = None

class Experience(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    description: Optional[str] = None
    achievements: Optional[List[str]] = None

class Project(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    technologies: Optional[List[str]] = None
    url: Optional[str] = None
    github: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None

class Certification(BaseModel):
    name: Optional[str] = None
    issuer: Optional[str] = None
    date: Optional[str] = None
    credential_id: Optional[str] = None
    url: Optional[str] = None

class ResumeData(BaseModel):
    contact: ContactInfo
    summary: Optional[str] = None
    skills: Optional[List[str]] = None
    education: Optional[List[Education]] = None
    experience: Optional[List[Experience]] = None
    projects: Optional[List[Project]] = None
    certifications: Optional[List[Certification]] = None
    achievements: Optional[List[str]] = None

    class Config:
        json_schema_extra = {
            "example": {
                "contact": {
                    "name": "John Doe",
                    "email": "john.doe@example.com",
                    "phone": "+1-234-567-8900",
                    "location": "San Francisco, CA",
                    "links": {
                        "linkedin": "https://linkedin.com/in/johndoe",
                        "github": "https://github.com/johndoe"
                    }
                },
                "summary": "Experienced software developer...",
                "skills": ["Python", "JavaScript", "React"],
                "education": [
                    {
                        "degree": "Bachelor of Science",
                        "field": "Computer Science",
                        "institution": "University of Example",
                        "location": "Example City, State",
                        "start_date": "2018",
                        "end_date": "2022",
                        "gpa": "3.8/4.0"
                    }
                ],
                "experience": [
                    {
                        "title": "Software Engineer",
                        "company": "Tech Corp",
                        "location": "San Francisco, CA",
                        "start_date": "2022-01",
                        "end_date": "Present",
                        "description": "Developed web applications...",
                        "achievements": ["Led team of 5 developers", "Increased performance by 40%"]
                    }
                ],
                "projects": [
                    {
                        "name": "Portfolio Website",
                        "description": "A modern portfolio website",
                        "technologies": ["React", "Next.js", "Tailwind CSS"],
                        "url": "https://example.com",
                        "github": "https://github.com/johndoe/portfolio"
                    }
                ],
                "certifications": [
                    {
                        "name": "AWS Certified Solutions Architect",
                        "issuer": "Amazon Web Services",
                        "date": "2023-06",
                        "credential_id": "ABC123"
                    }
                ],
                "achievements": ["Published 10 open source projects", "Won hackathon 2023"]
            }
        }
