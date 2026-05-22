from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Profile, SkillCategory, Qualifications, Project, ContactMessage, ContactResponse
from data import profile, skills, qualifications, projects
from typing import List

app = FastAPI(title="Jackline's Portfolio API", version="1.0.0")

# ---------- CORS ----------
# Allows your frontend (running on a different origin) to call this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later replace * with your Vercel URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- Routes ----------
@app.get("/")
def root():
    return {"message": "Welcome to Jackline's Portfolio API 🚀"}

@app.get("/api/profile", response_model=Profile)
def get_profile():
    return profile

@app.get("/api/skills", response_model=List[SkillCategory])
def get_skills():
    return skills

@app.get("/api/qualifications", response_model=Qualifications)
def get_qualifications():
    return qualifications

@app.get("/api/projects", response_model=List[Project])
def get_projects():
    return projects

@app.post("/api/contact", response_model=ContactResponse)
def post_contact(msg: ContactMessage):
    # For now we just print. Later you can save to DB or send email.
    print(f"📩 New message from {msg.name} <{msg.email}>: {msg.message}")
    return ContactResponse(success=True, message="Thanks! Your message was received.")