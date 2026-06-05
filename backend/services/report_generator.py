from services.ai_summary import (
    generate_ai_summary,
    generate_leetcode_analysis,
    
)


def generate_report(
    analysis_results,
    dimensions,
    ml_prediction,
    job_role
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

    strengths = []
    weaknesses = []

    # -----------------------------
    # Technical Depth
    # -----------------------------

    if dimensions["technical_depth"] >= 70:

        strengths.append(
            "Strong technical skill diversity"
        )

    else:

        weaknesses.append(
            "Limited technology exposure"
        )

    # -----------------------------
    # Problem Solving
    # -----------------------------

    if dimensions["problem_solving"] >= 70:

        strengths.append(
            "Good problem-solving capability"
        )

    else:

        weaknesses.append(
            "Problem-solving profile can be improved"
        )

    # -----------------------------
    # Engineering Presence
    # -----------------------------

    if dimensions["engineering_presence"] >= 50:

        strengths.append(
            "Strong engineering presence on GitHub"
        )

    else:

        weaknesses.append(
            "Limited GitHub activity"
        )

    # -----------------------------
    # Project Maturity
    # -----------------------------

    if dimensions["project_maturity"] >= 50:

        strengths.append(
            "Good project maturity and implementation experience"
        )

    else:

        weaknesses.append(
            "Projects need better documentation and complexity"
        )

    # -----------------------------
    # Learning Activity
    # -----------------------------

    if dimensions["learning_activity"] >= 50:

        strengths.append(
            "Shows continuous learning and technology exploration"
        )

    else:

        weaknesses.append(
            "Limited evidence of continuous learning"
        )

    # -----------------------------
    # Resume-based Strengths
    # -----------------------------

    if resume_data.get("cgpa"):

        strengths.append(
            f"Academic CGPA: {resume_data['cgpa']}"
        )

    if len(
        resume_data.get(
            "achievements",
            []
        )
    ) > 0:

        strengths.append(
            "Has notable achievements and recognitions"
        )

    if len(
        resume_data.get(
            "leadership_roles",
            []
        )
    ) > 0:

        strengths.append(
            "Demonstrates leadership experience"
        )

    # -----------------------------
    # Recommendation
    # -----------------------------

    probability = ml_prediction["probability"]

    if probability >= 75:

        recommendation = (
            "Highly Recommended"
        )

    elif probability >= 50:

        recommendation = (
            "Recommended"
        )

    else:

        recommendation = (
            "Needs Further Evaluation"
        )

    # -----------------------------
    # AI Recruiter Summary
    # -----------------------------

    ai_summary = generate_ai_summary(
    analysis_results,
    dimensions
)

    # -----------------------------
    # LeetCode Analysis
    # -----------------------------

    leetcode_analysis = ""

    if "leetcode" in analysis_results:

      leetcode_analysis = (
        generate_leetcode_analysis(
            analysis_results[
                "leetcode"
            ]
        )
    )

    # -----------------------------
    # GitHub Project Notes
    # -----------------------------

    # -----------------------------
    # Final Report
    # -----------------------------

    return {

    "job_role":
        job_role,

    "candidate_name":
        resume_data.get("name"),

    "cgpa":
        resume_data.get("cgpa"),

    "candidate_summary":
        ai_summary[
            "executive_summary"
        ],

    "hiring_manager_notes":
        ai_summary[
            "hiring_manager_notes"
        ],

    "interview_focus_areas":
        ai_summary.get(
            "interview_focus_areas",
            []
        ),

    "hiring_risks":
        ai_summary.get(
            "hiring_risks",
            []
        ),

    "analysis_results":
        analysis_results,

   

    "leetcode_analysis":
        leetcode_analysis,

    "dimensions":
        dimensions,

    "ml_prediction":
        ml_prediction,

    "strengths":
        strengths,

    "weaknesses":
        weaknesses,

    "recommendation":
        recommendation
}