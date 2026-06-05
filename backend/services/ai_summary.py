import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)



def clean_list(items):
    seen = set()
    cleaned = []

    for item in items:
        if not item:
            continue

        value = str(item).strip()

        if not value:
            continue

        key = value.lower()

        if key not in seen:
            seen.add(key)
            cleaned.append(value)

    return cleaned


def generate_project_summary(project):

    if not project or not isinstance(project, dict):
        return "Repository analysis unavailable."

    readme = (project.get("readme") or "")[:4000]

    package_json = (project.get("package_json") or "")[:2000]

    requirements = (project.get("requirements") or "")[:2000]

    prompt = f"""
You are a senior software architect.

Analyze this GitHub repository.

Repository Name:
{project.get("name")}

Description:
{project.get("description")}

Language:
{project.get("language")}

Technologies:
{project.get("technologies")}

README:
{readme}

Package JSON:
{package_json}

Requirements:
{requirements}

Write a recruiter-friendly summary.

Include:
1. What the project does
2. Technologies used
3. Engineering complexity
4. Recruiter impression

Maximum 120 words.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception:
        return (
    f"{project.get('name')} is a software project built using "
    f"{project.get('language') or 'multiple technologies'}. "
    f"It demonstrates practical implementation and project development experience."
)

def generate_leetcode_analysis(leetcode):
    leetcode_data = leetcode["raw_data"]
    solved = leetcode_data.get("problems_solved", 0)
    easy = leetcode_data.get("easy", 0)
    medium = leetcode_data.get("medium", 0)
    hard = leetcode_data.get("hard", 0)
    rating = leetcode_data.get("contest_rating", 0)
    

    analysis = (
        f"The candidate has solved {solved} LeetCode problem(s), "
        f"including {easy} easy, {medium} medium, and {hard} hard problem(s). "
    )

    if solved == 0:
        analysis += (
            "There is currently no visible LeetCode problem-solving activity, "
            "so algorithmic ability should be evaluated through interviews or coding tests."
        )
    elif solved < 50:
        analysis += (
            "This indicates an early-stage problem-solving profile. "
            "The candidate may have basic exposure to coding practice, but further DSA assessment is recommended."
        )
    elif solved < 200:
        analysis += (
            "This indicates a developing problem-solving profile with consistent practice across basic and intermediate problems."
        )
    else:
        analysis += (
            "This indicates a strong problem-solving profile with meaningful coding practice."
        )

    if hard >= 20:
        analysis += (
            " The presence of hard-level problems suggests exposure to advanced algorithmic thinking."
        )

    if rating and rating >= 1500:
        analysis += (
            f" A contest rating of {rating} shows competitive programming participation."
        )
    elif rating == 0:
        analysis += (
            " No contest rating is available, so contest performance is not currently measurable."
        )

    return analysis


def generate_fallback_summary(
    analysis_results,
    dimensions
):

    resume_data = (
        analysis_results
        .get("resume", {})
        .get("raw_data", {})
    )

    github_data = (
        analysis_results
        .get("github", {})
        .get("raw_data", {})
    )

    leetcode_data = (
        analysis_results
        .get("leetcode", {})
        .get("raw_data", {})
    )

    name = (
        resume_data.get("name")
        or "The candidate"
    )

    skills = ", ".join(

        clean_list(
            resume_data.get(
                "skills",
                []
            )
        )[:10]

    ) or "the listed technical skills"

    projects = ", ".join(

        clean_list(
            resume_data.get(
                "projects_list",
                []
            )
        )[:4]

    ) or "the listed projects"

    achievements = clean_list(

        resume_data.get(
            "achievements",
            []
        )

    )[:3]

    achievement_text = (

        " Notable achievements include "
        + ", ".join(achievements)
        + "."

        if achievements

        else ""

    )

    sources_used = list(
        analysis_results.keys()
    )

    executive_summary = (

        f"{name} demonstrates a technical profile with experience in {skills}. "

        f"The candidate has worked on projects such as {projects}. "

        f"The evaluation was performed using "

        f"{', '.join(sources_used)}. "

        f"{achievement_text}"

    )

    hiring_manager_notes = [

        f"Technical Depth: {dimensions.get('technical_depth',0)}/100.",

        f"Problem Solving: {dimensions.get('problem_solving',0)}/100.",

        f"Project Maturity: {dimensions.get('project_maturity',0)}/100.",

        f"Learning Activity: {dimensions.get('learning_activity',0)}/100.",

        f"Engineering Presence: {dimensions.get('engineering_presence',0)}/100.",

        "Validate practical skills during technical interviews."
    ]

    return {

        "executive_summary":
            executive_summary,

        "hiring_manager_notes":
            hiring_manager_notes,

        "interview_focus_areas": [

            "Technical implementation",

            "Problem solving",

            "Project ownership",

            "Communication",

            "Role-specific knowledge"
        ],

        "hiring_risks": [

            "Further technical validation recommended"
        ]
    }


def parse_gemini_response(text):

    result = {

        "executive_summary": "",

        "hiring_manager_notes": [],

        "interview_focus_areas": [],

        "hiring_risks": []
    }

    try:

        # ------------------------
        # Executive Summary
        # ------------------------

        if "Executive Summary:" in text:

            start = text.find(
                "Executive Summary:"
            ) + len(
                "Executive Summary:"
            )

            end = len(text)

            if "Hiring Manager Notes:" in text:

                end = text.find(
                    "Hiring Manager Notes:"
                )

            result[
                "executive_summary"
            ] = text[
                start:end
            ].strip()

        # ------------------------
        # Hiring Manager Notes
        # ------------------------

        if "Hiring Manager Notes:" in text:

            start = text.find(
                "Hiring Manager Notes:"
            ) + len(
                "Hiring Manager Notes:"
            )

            end = len(text)

            if "Interview Focus Areas:" in text:

                end = text.find(
                    "Interview Focus Areas:"
                )

            notes_text = text[
                start:end
            ].strip()

            for line in notes_text.split("\n"):

                cleaned = (
                    line.strip()
                    .lstrip(
                        "-•1234567890. "
                    )
                    .strip()
                )

                if cleaned:

                    result[
                        "hiring_manager_notes"
                    ].append(
                        cleaned
                    )

        # ------------------------
        # Interview Focus Areas
        # ------------------------

        if "Interview Focus Areas:" in text:

            start = text.find(
                "Interview Focus Areas:"
            ) + len(
                "Interview Focus Areas:"
            )

            end = len(text)

            if "Hiring Risks:" in text:

                end = text.find(
                    "Hiring Risks:"
                )

            focus_text = text[
                start:end
            ].strip()

            for line in focus_text.split("\n"):

                cleaned = (
                    line.strip()
                    .lstrip(
                        "-•1234567890. "
                    )
                    .strip()
                )

                if cleaned:

                    result[
                        "interview_focus_areas"
                    ].append(
                        cleaned
                    )

        # ------------------------
        # Hiring Risks
        # ------------------------

        if "Hiring Risks:" in text:

            start = text.find(
                "Hiring Risks:"
            ) + len(
                "Hiring Risks:"
            )

            risks_text = text[
                start:
            ].strip()

            for line in risks_text.split("\n"):

                cleaned = (
                    line.strip()
                    .lstrip(
                        "-•1234567890. "
                    )
                    .strip()
                )

                if cleaned:

                    result[
                        "hiring_risks"
                    ].append(
                        cleaned
                    )

        return result

    except Exception as error:

        print(
            "Parser Error:",
            error
        )

        return {

            "executive_summary": text,

            "hiring_manager_notes": [],

            "interview_focus_areas": [],

            "hiring_risks": []
        }


def generate_ai_summary(
    analysis_results,
    dimensions
):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return generate_fallback_summary(
            analysis_results,
            dimensions
        )

    resume_data = (
        analysis_results
        .get("resume", {})
        .get("raw_data", {})
    )

    candidate_name = (
        resume_data.get("name")
        or "Candidate"
    )

    job_role = (
        resume_data.get("job_role")
        or "Not specified"
    )

    candidate_data = ""

    for analyzer_name, analyzer_result in analysis_results.items():

        raw_data = analyzer_result.get(
            "raw_data",
            {}
        )

        candidate_data += f"""

Source:
{analyzer_name.upper()}

Data:
{raw_data}
"""

    prompt = f"""
You are a senior technical recruiter.

Analyze the candidate using all available sources.

Candidate Name:
{candidate_name}

Target Job Role:
{job_role}

Available Candidate Data:
{candidate_data}

Dimension Scores:
Technical Depth: {dimensions.get("technical_depth", 0)}/100
Problem Solving: {dimensions.get("problem_solving", 0)}/100
Project Maturity: {dimensions.get("project_maturity", 0)}/100
Learning Activity: {dimensions.get("learning_activity", 0)}/100
Engineering Presence: {dimensions.get("engineering_presence", 0)}/100

Generate exactly these sections:

Executive Summary:
Write 3 professional recruiter-style paragraphs.

Hiring Manager Notes:
Write 6 concise bullet points.

Interview Focus Areas:
Write 5 concise bullet points.

Hiring Risks:
Write 3 concise bullet points.

Rules:
- Do not invent information.
- Use only the provided data.
- Consider all available analyzers.
- If Instagram data exists, treat it only as supplementary social/profile context.
- Do not mention missing sources.
- Keep the tone professional.
- Do not use markdown tables.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )

        parsed = parse_gemini_response(
            response.text
        )

        if not parsed.get("hiring_manager_notes"):
            fallback = generate_fallback_summary(
                analysis_results,
                dimensions
            )

            parsed["hiring_manager_notes"] = fallback[
                "hiring_manager_notes"
            ]

        return parsed

    except Exception as error:
        print("Gemini summary error:", error)

        return generate_fallback_summary(
            analysis_results,
            dimensions
        )
def generate_instagram_summary(
    instagram_data
):
    prompt = f"""
You are a recruiter.

Analyze this public Instagram profile.

Username:
{instagram_data.get("username")}

Bio:
{instagram_data.get("bio")}

Followers:
{instagram_data.get("followers")}

Following:
{instagram_data.get("following")}

Posts:
{instagram_data.get("posts")}

Generate:

1. Communication Style
2. Public Interests
3. Personal Branding
4. Community Engagement
5. Professional Relevance

Keep it professional.
Do not make unsupported assumptions.
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )

        return {
            "instagram_summary":
                response.text
        }

    except Exception:

        return {
            "instagram_summary":
                "Unable to generate Instagram summary."
        }