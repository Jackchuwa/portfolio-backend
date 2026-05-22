from models import Profile, SkillCategory, Qualifications, QualificationItem, Project

profile = Profile(
    name="Jackline Hamisi Chuwa",
    title="Cloud Computing Student & Aspiring Cloud Engineer / Data Analyst",
    intro="Final-year Data Science student in Dar es Salaam, Tanzania, passionate about cloud-native development and turning ideas into real solutions.",
    bio="I'm a final-year Data Science student at the East Africa Statistical Training Centre (EASTC). I love learning how cloud platforms power modern apps and how data can drive smart decisions.",
    interest="Cloud engineering, data analysis, and building reliable systems that scale.",
    goal="To master cloud computing fundamentals and deploy real-world apps on platforms like Vercel and Render."
)

skills = [
    SkillCategory(category="Programming", items=["Python", "HTML", "CSS", "JavaScript"]),
    SkillCategory(category="Tools", items=["Vercel", "Render", "Git", "Microsoft Excel"]),
    SkillCategory(category="Databases", items=["SQL", "MySQL", "PostgreSQL"]),
    SkillCategory(category="Soft Skills", items=["Communication", "Teamwork", "Problem Solving"]),
]

qualifications = Qualifications(
    education=[
        QualificationItem(
            title="BSc Data Science (Final Year)",
            org="East Africa Statistical Training Centre (EASTC)",
            period="2023 — 2026"
        ),
        QualificationItem(
            title="High School Certificate",
            org="Mabwe Tumaini Girls Secondary School",
            period="Completed"
        ),
    ],
    certifications=[],
    training=[
        QualificationItem(
            title="Field Training — Monitoring Unit",
            org="ICT Pack Solutions",
            period="Field Attachment"
        ),
    ],
)

projects = [
    Project(
        title="Student Data Dashboard",
        description="A simple dashboard to visualize student performance using Python and Excel data.",
        tech=["Python", "Excel", "Pandas"],
        github="https://github.com/Jackchuwa",
        live=""
    ),
    Project(
        title="Personal Portfolio Website",
        description="My personal portfolio built with HTML, CSS, and JavaScript, connected to a FastAPI backend.",
        tech=["HTML", "CSS", "JavaScript", "FastAPI"],
        github="https://github.com/Jackchuwa",
        live=""
    ),
    Project(
        title="Sales Records SQL Project",
        description="A small SQL project for storing and querying sales records using MySQL.",
        tech=["SQL", "MySQL"],
        github="https://github.com/Jackchuwa",
        live=""
    ),
]