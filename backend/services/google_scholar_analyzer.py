from scholarly import scholarly


def analyze_google_scholar(author_name):

    try:

        search_query = scholarly.search_author(
            author_name
        )

        author = next(search_query)

        author = scholarly.fill(
            author,
            sections=[
                "indices"
            ]
        )

        citations = author.get(
            "citedby",
            0
        )

        h_index = author.get(
            "hindex",
            0
        )

        i10_index = author.get(
            "i10index",
            0
        )

        return {

            "raw_data": {

                "author_name":
                    author_name,

                "citations":
                    citations,

                "h_index":
                    h_index,

                "i10_index":
                    i10_index
            },

            "scores": {

                "technical_depth":

                    min(
                        h_index * 8,
                        100
                    ),

                "problem_solving":
                    0,

                "project_maturity":

                    min(
                        i10_index * 5,
                        100
                    ),

                "learning_activity":

                    min(
                        citations // 10,
                        100
                    ),

                "engineering_presence":

                    min(
                        h_index * 5,
                        100
                    )
            }
        }

    except Exception as e:

        print(
        "Scholar Error:"
    )

        print(type(e))

        print(str(e))

        return {

            "raw_data": {

                "author_name":
                    author_name,

                "citations": 0,

                "h_index": 0,

                "i10_index": 0
            },

            "scores": {

                "technical_depth": 0,

                "problem_solving": 0,

                "project_maturity": 0,

                "learning_activity": 0,

                "engineering_presence": 0
            }
        }