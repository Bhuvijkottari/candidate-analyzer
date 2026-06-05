from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

from services.resume_analyzer import analyze_resume
from services.github_analyzer import analyze_github
from services.leetcode_analyzer import analyze_leetcode
from services.scoring_engine import calculate_candidate_dimensions
from services.report_generator import generate_report
from services.ml_predictor import predict_candidate
from services.testscore_analyzer import analyze_testscore
from services.codechef_analyzer import (
    analyze_codechef
)
from services.gfg_analyzer import (
    analyze_gfg
)
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Candidate Analyzer Backend Running"
    }


@app.post("/analyze")
async def analyze_candidate(

    resume: UploadFile = File(...),

    github_username: str = Form(""),

    leetcode_username: str = Form(""),

    test_score: int = Form(0),

    codechef_username: str = Form(""),
    gfg_username: str = Form(""),

    job_role: str = Form(...)
):

    analysis_results = {}

    resume_result = await analyze_resume(
    resume,
    job_role
)

    analysis_results["resume"] = resume_result

    if github_username:

       github_result = analyze_github(
        github_username
    )

       analysis_results["github"] = github_result

    if leetcode_username:

       leetcode_result = analyze_leetcode(
        leetcode_username
    )

       analysis_results["leetcode"] = leetcode_result

    if test_score:

        testscore_result = analyze_testscore(
        test_score
    )

        analysis_results["testscore"] = (
        testscore_result
    )

    if codechef_username:

       codechef_result = analyze_codechef(
        codechef_username
    )

       analysis_results["codechef"] = (
        codechef_result
    )

    if gfg_username:

       gfg_result = analyze_gfg(
        gfg_username
    )
  

       analysis_results["gfg"] = (
        gfg_result
    )
    

    dimensions = calculate_candidate_dimensions(
    analysis_results
)

    ml_prediction = predict_candidate(
    dimensions
)

    report = generate_report(
    analysis_results,
    dimensions,
    ml_prediction,
    job_role
)

    return report
