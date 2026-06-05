import requests
from bs4 import BeautifulSoup
import re


def analyze_gfg(username):

    try:

        urls = [
    f"https://www.geeksforgeeks.org/profile/{username}",
    f"https://www.geeksforgeeks.org/user/{username}/"
]

        response = None

        for url in urls:

            try:

                response = requests.get(
                    url,
                    timeout=10,
                    headers={
                        "User-Agent":
                        "Mozilla/5.0"
                    }
                )
                

                if response.status_code == 200:
                    break

            except:
                continue

        if not response or response.status_code != 200:

            raise Exception(
                "Unable to fetch GFG profile"
            )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        profile_text = soup.get_text(
            separator=" ",
            strip=True
        )

        coding_score = 0

        # -----------------------
        # Method 1
        # -----------------------

        match = re.search(
            r'Coding\s*Score.*?(\d+)',
            profile_text,
            re.IGNORECASE
        )

        if match:

            coding_score = int(
                match.group(1)
            )

        # -----------------------
        # Method 2 (fallback)
        # -----------------------

        if coding_score == 0:

            all_numbers = re.findall(
                r'\b\d+\b',
                profile_text
            )

            if all_numbers:

                numbers = [
                    int(x)
                    for x in all_numbers
                ]

                reasonable_scores = [

                    n

                    for n in numbers

                    if 0 < n < 50000
                ]

                if reasonable_scores:

                    coding_score = max(
                        reasonable_scores
                    )

        return {

            "raw_data": {

                "username":
                    username,

                "coding_score":
                    coding_score
            },

            "scores": {

                "technical_depth":

                    min(
                        coding_score // 20,
                        100
                    ),

                "problem_solving":

                    min(
                        coding_score // 15,
                        100
                    ),

                "project_maturity":
                    0,

                "learning_activity":

                    min(
                        coding_score // 20,
                        100
                    ),

                "engineering_presence":
                    0
            }
        }

    except Exception as e:

        print(
            "GFG Error:",
            e
        )

        return {

            "raw_data": {

                "username":
                    username,

                "coding_score":
                    0
            },

            "scores": {

                "technical_depth": 0,

                "problem_solving": 0,

                "project_maturity": 0,

                "learning_activity": 0,

                "engineering_presence": 0
            }
        }