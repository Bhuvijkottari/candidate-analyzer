import requests

def analyze_leetcode(username):

    url = "https://leetcode.com/graphql"

    query = """
    query getUserProfile($username: String!) {
      matchedUser(username: $username) {
        submitStats {
          acSubmissionNum {
            difficulty
            count
          }
        }

        profile {
          ranking
        }
      }

      userContestRanking(username: $username) {
        rating
      }
    }
    """

    variables = {
        "username": username
    }

    response = requests.post(
        url,
        json={
            "query": query,
            "variables": variables
        }
    )

    data = response.json()

    matched_user = data.get("data", {}).get("matchedUser")

    if not matched_user:

      return {

        "raw_data": {

            "username": username,

            "problems_solved": 0,

            "easy": 0,

            "medium": 0,

            "hard": 0,

            "contest_rating": 0,

            "ranking": 0
        },

        "scores": {

            "technical_depth": 0,

            "problem_solving": 0,

            "project_maturity": 0,

            "learning_activity": 0,

            "engineering_presence": 0
        }
    }

    submissions = matched_user["submitStats"]["acSubmissionNum"]

    easy = 0
    medium = 0
    hard = 0
    total = 0

    for item in submissions:

        difficulty = item["difficulty"]

        if difficulty == "Easy":
            easy = item["count"]

        elif difficulty == "Medium":
            medium = item["count"]

        elif difficulty == "Hard":
            hard = item["count"]

        elif difficulty == "All":
            total = item["count"]

    contest = data.get("data", {}).get(
        "userContestRanking"
    )

    rating = 0

    if contest:
        rating = int(contest.get("rating", 0))

    ranking = matched_user["profile"]["ranking"]

    return {

    "raw_data": {

        "username":
            username,

        "problems_solved":
            total,

        "easy":
            easy,

        "medium":
            medium,

        "hard":
            hard,

        "contest_rating":
            rating,

        "ranking":
            ranking
    },

    "scores": {

        "technical_depth":

            min(
                (
                    total // 5
                ) +
                (
                    medium //2
                ),
                100
            ),

        "problem_solving":

            min(
                (
                    total // 5
                ) +
                (
                    hard * 3
                ) +
                (
                    rating // 100
                ),
                100
            ),

        "project_maturity":

            min(
                total // 20,
                100
            ),

        "learning_activity":

            min(
                (
                    total // 10
                ) +
                (
                    rating // 200
                ),
                100
            ),

        "engineering_presence":

            min(
                rating // 50,
                100
            )
    }
}