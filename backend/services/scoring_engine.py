def calculate_candidate_dimensions(
    analysis_results
):

    dimensions = {

        "technical_depth": 0,

        "problem_solving": 0,

        "project_maturity": 0,

        "learning_activity": 0,

        "engineering_presence": 0
    }

    analyzer_count = 0

    for analyzer_name, analyzer_data in analysis_results.items():

        if "scores" not in analyzer_data:
            continue

        scores = analyzer_data["scores"]

        dimensions["technical_depth"] += \
            scores.get(
                "technical_depth",
                0
            )

        dimensions["problem_solving"] += \
            scores.get(
                "problem_solving",
                0
            )

        dimensions["project_maturity"] += \
            scores.get(
                "project_maturity",
                0
            )

        dimensions["learning_activity"] += \
            scores.get(
                "learning_activity",
                0
            )

        dimensions["engineering_presence"] += \
            scores.get(
                "engineering_presence",
                0
            )

        analyzer_count += 1

    if analyzer_count > 0:

        for key in dimensions:

            dimensions[key] = int(
                dimensions[key] / analyzer_count
            )

    return dimensions