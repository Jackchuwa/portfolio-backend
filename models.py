from pydantic import BaseModel, EmailStr
from typing import List

# ---------- Profile ----------
class Profile(BaseModel):
    name: str
    title: str
    intro: str
    bio: str
    interest: str
    goal: str

# ---------- Skills ----------
class SkillCategory(BaseModel):
    category: str
    items: List[str]

# ---------- Qualifications ----------
class QualificationItem(BaseModel):
    title: str
    org: str
    period: str

class Qualifications(BaseModel):
    education: List[QualificationItem]
    certifications: List[QualificationItem]
    training: List[QualificationItem]

# ---------- Projects ----------
class Project(BaseModel):
    title: str
    description: str
    tech: List[str]
    github: str
    live: str

# ---------- Contact form ----------
class ContactMessage(BaseModel):
    name: str
    email: EmailStr
    message: str

class ContactResponse(BaseModel):
    success: bool
    message: str