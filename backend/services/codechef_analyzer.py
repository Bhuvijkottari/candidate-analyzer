import requests
from bs4 import BeautifulSoup


def analyze_codechef(username):

    try:

        url = f"https://www.codechef.com/users/{username}"

        response = requests.get(
            url,
            timeout=10
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        rating = 0

        stars = "0★"

        current_rating = soup.find(
            class_="rating-number"
        )

        if current_rating:

            rating = int(
                current_rating.text.strip()
            )

        star_element = soup.find(
            class_="rating"
        )

        if star_element:

            stars = (
                star_element.text
                .strip()
            )

        return {

            "raw_data": {

                "username":
                    username,

                "rating":
                    rating,

                "stars":
                    stars
            },

            "scores": {

                "technical_depth":

                    min(
                        rating // 40,
                        100
                    ),

                "problem_solving":

                    min(
                        rating // 35,
                        100
                    ),

                "project_maturity":
                    0,

                "learning_activity":

                    min(
                        rating // 50,
                        100
                    ),

                "engineering_presence":
                    0
            }
        }

    except Exception as e:

        print(
            "CodeChef Error:",
            e
        )

        return {

            "raw_data": {

                "username":
                    username,

                "rating": 0,

                "stars": "0★"
            },

            "scores": {

                "technical_depth": 0,

                "problem_solving": 0,

                "project_maturity": 0,

                "learning_activity": 0,

                "engineering_presence": 0
            }
        }
