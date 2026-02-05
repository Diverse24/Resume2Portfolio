from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel
from typing import Optional, Dict, Any
import json
import os
from pathlib import Path

router = APIRouter()

TEMPLATES_DIR = Path(__file__).parent.parent / "templates"

class PortfolioRequest(BaseModel):
    template: str
    resume_data: Dict[str, Any]

@router.post("/generate")
async def generate_portfolio(request: PortfolioRequest):
    """
    Generate a portfolio from resume data using a template
    """
    try:
        # Validate template
        valid_templates = ["developer", "data-scientist"]
        if request.template not in valid_templates:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid template. Valid options: {', '.join(valid_templates)}"
            )
        
        # Generate portfolio HTML
        portfolio_html = await generate_portfolio_html(
            request.template,
            request.resume_data
        )
        
        return {
            "success": True,
            "html": portfolio_html,
            "template": request.template
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/export")
async def export_portfolio(request: PortfolioRequest):
    """
    Export portfolio as downloadable HTML file
    """
    try:
        portfolio_html = await generate_portfolio_html(
            request.template,
            request.resume_data
        )
        
        return Response(
            content=portfolio_html,
            media_type="text/html",
            headers={
                "Content-Disposition": f'attachment; filename="portfolio_{request.template}.html"'
            }
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/templates")
async def list_templates():
    """
    List available portfolio templates
    """
    return {
        "templates": [
            {
                "id": "developer",
                "name": "Developer Portfolio",
                "description": "Modern portfolio template for software developers"
            },
            {
                "id": "data-scientist",
                "name": "Data Scientist Portfolio",
                "description": "Professional portfolio template for data scientists"
            }
        ]
    }

async def generate_portfolio_html(template: str, resume_data: Dict[str, Any]) -> str:
    """
    Generate portfolio HTML from template and resume data
    """
    template_path = TEMPLATES_DIR / template / "index.html"
    
    if not template_path.exists():
        raise FileNotFoundError(f"Template not found: {template_path}")
    
    # Read template
    with open(template_path, 'r', encoding='utf-8') as f:
        html_template = f.read()
    
    # Replace placeholders with actual data
    html = html_template
    
    # Replace contact info
    contact = resume_data.get("contact", {}) or {}
    html = html.replace("{{name}}", contact.get("name", "Your Name") or "Your Name")
    
    # Replace contact links with proper HTML
    email = contact.get("email", "") or ""
    if email:
        html = html.replace('<span id="email-link"></span>', f'<a href="mailto:{email}">{email}</a>')
    else:
        html = html.replace('<span id="email-link"></span>', '')
    
    phone = contact.get("phone", "") or ""
    if phone:
        html = html.replace('<span id="phone-span"></span>', f'<span>{phone}</span>')
    else:
        html = html.replace('<span id="phone-span"></span>', '')
    
    location = contact.get("location", "") or ""
    if location:
        html = html.replace('<span id="location-span"></span>', f'<span>{location}</span>')
    else:
        html = html.replace('<span id="location-span"></span>', '')
    
    links = contact.get("links", {}) or {}
    linkedin = links.get("linkedin", "") or ""
    if linkedin:
        html = html.replace('<span id="linkedin-link"></span>', f'<a href="{linkedin}" target="_blank">LinkedIn</a>')
    else:
        html = html.replace('<span id="linkedin-link"></span>', '')
    
    github = links.get("github", "") or ""
    if github:
        html = html.replace('<span id="github-link"></span>', f'<a href="{github}" target="_blank">GitHub</a>')
    else:
        html = html.replace('<span id="github-link"></span>', '')
    
    website = links.get("website", "") or ""
    if website:
        html = html.replace('<span id="website-link"></span>', f'<a href="{website}" target="_blank">Website</a>')
    else:
        html = html.replace('<span id="website-link"></span>', '')
    
    # Replace summary
    summary = resume_data.get("summary", "") or ""
    html = html.replace("{{summary}}", summary)
    
    # Replace skills
    skills = resume_data.get("skills", []) or []
    skills_html = "".join([f'<span class="skill-tag">{skill}</span>' for skill in skills if skill])
    html = html.replace("{{skills}}", skills_html)
    
    # Replace education
    education = resume_data.get("education", []) or []
    education_html = ""
    for edu in education:
        if not edu:
            continue
        degree = edu.get("degree", "")
        field = edu.get("field", "")
        institution = edu.get("institution", "")
        location = edu.get("location", "")
        start_date = edu.get("start_date", "")
        end_date = edu.get("end_date", "")
        gpa = edu.get("gpa", "")
        
        edu_str = f"{degree}"
        if field:
            edu_str += f" in {field}"
        if institution:
            edu_str += f"<br>{institution}"
        if location:
            edu_str += f", {location}"
        if start_date or end_date:
            edu_str += f"<br>{start_date} - {end_date}"
        if gpa:
            edu_str += f" | GPA: {gpa}"
        
        education_html += f'<div class="education-item"><p>{edu_str}</p></div>'
    html = html.replace("{{education}}", education_html if education_html else "<p>No education information available.</p>")
    
    # Replace experience
    experience = resume_data.get("experience", []) or []
    experience_html = ""
    for exp in experience:
        if not exp:
            continue
        title = exp.get("title", "")
        company = exp.get("company", "")
        location = exp.get("location", "")
        start_date = exp.get("start_date", "")
        end_date = exp.get("end_date", "")
        description = exp.get("description", "")
        achievements = exp.get("achievements", []) or []
        
        exp_html = f'<div class="experience-item">'
        exp_html += f'<h3>{title}</h3>'
        if company:
            exp_html += f'<h4>{company}'
            if location:
                exp_html += f' • {location}'
            exp_html += '</h4>'
        if start_date or end_date:
            exp_html += f'<p class="date">{start_date} - {end_date}</p>'
        if description:
            exp_html += f'<p>{description}</p>'
        if achievements:
            exp_html += '<ul>'
            for achievement in achievements:
                if achievement:
                    exp_html += f'<li>{achievement}</li>'
            exp_html += '</ul>'
        exp_html += '</div>'
        experience_html += exp_html
    html = html.replace("{{experience}}", experience_html if experience_html else "<p>No experience information available.</p>")
    
    # Replace projects
    projects = resume_data.get("projects", []) or []
    projects_html = ""
    for proj in projects:
        if not proj:
            continue
        name = proj.get("name", "")
        description = proj.get("description", "")
        technologies = proj.get("technologies", []) or []
        url = proj.get("url", "")
        github = proj.get("github", "")
        
        proj_html = f'<div class="project-item">'
        proj_html += f'<h3>{name}</h3>'
        if description:
            proj_html += f'<p>{description}</p>'
        if technologies:
            tech_tags = "".join([f'<span class="tech-tag">{tech}</span>' for tech in technologies if tech])
            proj_html += f'<div class="tech-stack">{tech_tags}</div>'
        links_html = ""
        if url:
            links_html += f'<a href="{url}" target="_blank" class="project-link">Live Demo</a>'
        if github:
            links_html += f'<a href="{github}" target="_blank" class="project-link">GitHub</a>'
        if links_html:
            proj_html += f'<div class="project-links">{links_html}</div>'
        proj_html += '</div>'
        projects_html += proj_html
    html = html.replace("{{projects}}", projects_html if projects_html else "<p>No projects information available.</p>")
    
    # Replace certifications
    certifications = resume_data.get("certifications", []) or []
    certs_html = ""
    for cert in certifications:
        if not cert:
            continue
        name = cert.get("name", "")
        issuer = cert.get("issuer", "")
        date = cert.get("date", "")
        credential_id = cert.get("credential_id", "")
        url = cert.get("url", "")
        
        cert_str = f"{name}"
        if issuer:
            cert_str += f" - {issuer}"
        if date:
            cert_str += f" ({date})"
        if credential_id:
            cert_str += f" | ID: {credential_id}"
        
        cert_html = f'<div class="cert-item">'
        if url:
            cert_html += f'<a href="{url}" target="_blank">{cert_str}</a>'
        else:
            cert_html += f'<p>{cert_str}</p>'
        cert_html += '</div>'
        certs_html += cert_html
    
    if certs_html:
        html = html.replace("{{certifications}}", certs_html)
        html = html.replace('id="certifications-section" class="section" style="display: none;"', 'id="certifications-section" class="section"')
    else:
        html = html.replace("{{certifications}}", "<p>No certifications available.</p>")
        # Keep section hidden
    
    # Replace achievements
    achievements = resume_data.get("achievements", []) or []
    achievements_html = ""
    if achievements:
        achievements_html = "<ul>"
        for achievement in achievements:
            if achievement:
                achievements_html += f'<li>{achievement}</li>'
        achievements_html += "</ul>"
    
    if achievements_html:
        html = html.replace("{{achievements}}", achievements_html)
        html = html.replace('id="achievements-section" class="section achievements" style="display: none;"', 'id="achievements-section" class="section achievements"')
    else:
        html = html.replace("{{achievements}}", "<p>No achievements listed.</p>")
        # Keep section hidden
    
    return html
