def analyze_testscore(
    score
):

    try:

        score = int(score)

    except:

        score = 0

    score = max(
        0,
        min(score, 100)
    )

    return {

        "raw_data": {

            "score": score
        },

        "scores": {

            "technical_depth":
                score,

            "problem_solving":
                score,

            "project_maturity":
                0,

            "learning_activity":
                int(score * 0.5),

            "engineering_presence":
                0
        }
    }