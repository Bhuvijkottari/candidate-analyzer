import fitz
import spacy
import re

nlp = spacy.load("en_core_web_sm")

SKILLS_DB = [

    # Languages
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "javascript",
    "typescript",
    "kotlin",

    # Frontend
    "react",
    "react native",
    
    "next.js",
    "html",
    "css",
    "bootstrap",
    "tailwind",

    # Backend
    
    "node.js",
    "express",
    "fastapi",
    "flask",
    "django",

    # Databases
    "mongodb",
    "mysql",
    "postgresql",
    "firebase",
    "sql",

    # AI / ML
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "opencv",
    "nlp",

    # Tools
    "git",
    "github",
    "docker",
    "aws",
    "vercel",
    "postman",

    # Mobile
    "android studio",

    # Game Development
    "unity"
]

CERTIFICATION_KEYWORDS = [
    "certification",
    "certified",
    "course",
    "udemy",
    "coursera",
    "nptel"
]

LEADERSHIP_KEYWORDS = [
    "lead",
    "leader",
    "coordinator",
    "organizer",
    "president",
    "chair",
    "webmaster",
    "founding member"
]

EXPERIENCE_KEYWORDS = [
    "intern",
    "experience",
    "worked",
    "developer",
    "engineer"
]

ACHIEVEMENT_KEYWORDS = [
    "winner",
    "runner-up",
    "award",
    "hackathon",
    "achievement",
    "prize",
    "rank",
    "finalist",
    "selected among",
    "top"
]

BAD_SKILLS = {
    "2 years",
    "89%",
    "applications",
    "building",
    "tracking",
    "management",
    "communication",
    "leadership",
    "technologies",
    "tools"
}


async def analyze_resume(resume, job_role):

    contents = await resume.read()

    with open("temp_resume.pdf", "wb") as f:
        f.write(contents)

    pdf = fitz.open("temp_resume.pdf")

    text = ""

    for page in pdf:
        text += page.get_text()

    lower_text = text.lower()

    doc_nlp = nlp(text)

    # ----------------------------------
    # Name Extraction
    # ----------------------------------

    # ----------------------------------
# Name Extraction
# ----------------------------------

    lines = [

    line.strip()

    for line in text.split("\n")

    if line.strip()
]

    name = None

    if len(lines) > 0:

       first_line = lines[0]

       if len(first_line.split()) <= 4:

          name = first_line

    if not name:

       for ent in doc_nlp.ents:

          if ent.label_ == "PERSON":

             if len(ent.text.split()) >= 2:

                name = ent.text
                break

    # ----------------------------------
    # CGPA Extraction
    # ----------------------------------

    cgpa = None

    cgpa_patterns = [

        r'cgpa[:\s]*([0-9]+(?:\.[0-9]+)?)',

        r'([0-9]+\.[0-9]+)\s*/\s*10',

        r'cgpa\s*of\s*([0-9]+\.[0-9]+)'
    ]

    for pattern in cgpa_patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        if match:

            cgpa = match.group(1)
            break

    # ----------------------------------
# Skill Extraction
# ----------------------------------

    detected_skills = []
    skills_text = ""

    for i, line in enumerate(lines):

       heading = line.lower().strip()

       if heading in [
        "skills",
        "technical skills",
        "technical competencies",
        "core competencies",
        "skills & abilities"
    ]:

        j = i + 1

        while j < len(lines):

            next_line = lines[j].strip()
            next_heading = next_line.lower().strip()

            if next_heading in [
    "projects",
    "education",
    "experience",
    "internships",
    "certifications",
    "achievements",
    "leadership",
    "positions of responsibility",
    "organizations",
    "organization",
    "activities",
    "extracurricular activities",
    "work experience",
    "responsibilities",
    "summary"
    
]:
                break

            skills_text += " " + next_line

            j += 1

        break

    if skills_text:

      for item in re.split(
        r"[,|•;/]",
        skills_text
    ):

        skill = item.strip()

        if ":" in skill:
            skill = skill.split(
                ":",
                1
            )[1].strip()

        if skill:
            detected_skills.append(
                skill
            )

    detected_skills = list(
    dict.fromkeys(
        detected_skills
    )
)
    # ----------------------------------
    # Organizations
    # ----------------------------------

    organizations = []

    for ent in doc_nlp.ents:

        if ent.label_ == "ORG":

            organizations.append(
                ent.text
            )

    organizations = list(
        set(organizations)
    )

    # ----------------------------------
    # Resume Lines
    # ----------------------------------

    lines = [

        line.strip()

        for line in text.split("\n")

        if line.strip()
    ]

    # ----------------------------------
    # Projects Extraction
    # ----------------------------------

    projects_list = []

    for line in lines:

     if ":" in line:

        project_name = line.split(":")[0].strip()

        if (
            len(project_name) > 3
            and project_name.lower() not in [
                "projects",
                "coursework",
                "achievements"
            ]
        ):

            projects_list.append(
                project_name
            )

    projects_list = list(
       dict.fromkeys(projects_list)
)[:10]

    # ----------------------------------
    # Certifications
    # ----------------------------------

    certifications_list = []

    for line in lines:

        if any(

            keyword in line.lower()

            for keyword in CERTIFICATION_KEYWORDS
        ):

            certifications_list.append(
                line
            )

    certifications_list = list(
        set(certifications_list)
    )

    # ----------------------------------
    # Leadership
    # ----------------------------------

    leadership_roles = []

    for line in lines:

        if any(

            keyword in line.lower()

            for keyword in LEADERSHIP_KEYWORDS
        ):

            leadership_roles.append(
                line
            )

    leadership_roles = list(
        set(leadership_roles)
    )

    # ----------------------------------
    # Achievements
    # ----------------------------------

    achievements = []

    for line in lines:

      line_lower = line.lower()

      if line_lower == "achievements":
        continue

      if any(

        keyword in line_lower

        for keyword in ACHIEVEMENT_KEYWORDS

    ):

        achievements.append(line)

    achievements = list(
    dict.fromkeys(achievements)
)[:10]

    # ----------------------------------
    # Experience Count
    # ----------------------------------

    experience = 0

    for keyword in EXPERIENCE_KEYWORDS:

        experience += lower_text.count(
            keyword
        )

    # ----------------------------------
    # Counts
    # ----------------------------------

    certifications_count = len(
        certifications_list
    )

    leadership_count = len(
        leadership_roles
    )

    projects_count = len(
        projects_list
    )

    # ----------------------------------
    # Return
    # ----------------------------------

    return {

    "raw_data": {

        "name": name,

        "cgpa": cgpa,

        "skills": detected_skills,

        "skill_count": len(
            detected_skills
        ),

        "projects_list": projects_list,

        "projects": projects_count,

        "certifications_list":
            certifications_list,

        "certifications":
            certifications_count,

        "leadership_roles":
            leadership_roles,

        "leadership":
            leadership_count,

        "achievements":
            achievements,

        "experience_mentions":
            experience,

        "organizations":
            organizations,

        "resume_text":
            text,

        "job_role":
            job_role
    },

    "scores": {

        # Skills + experience

        "technical_depth":

            min(
                (
                    len(detected_skills) * 8
                ) +
                (
                    experience * 3
                ),
                100
            ),

        # Projects indicate problem solving

        "problem_solving":

            min(
                (
                    projects_count * 4
                ) +
                (
                    experience * 1
                ),
                40
            ),

        # Project quality

        "project_maturity":

            min(
                projects_count * 12,
                100
            ),

        # Certifications + learning

        "learning_activity":

            min(
                (
                    certifications_count * 15
                ) +
                (
                    len(detected_skills) * 2
                ),
                100
            ),

        # Leadership + achievements

        "engineering_presence":

            min(
                (
                    leadership_count * 15
                ) +
                (
                    len(achievements) * 10
                ),
                100
            )
    }
}