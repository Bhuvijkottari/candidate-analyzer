
from services.ai_summary import (
    generate_project_summary
)
import requests
import base64
import json 
import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}

def get_repo_file(owner, repo, filename):

    url = f"https://api.github.com/repos/{owner}/{repo}/contents/{filename}"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return None

    data = response.json()

    content = base64.b64decode(
        data["content"]
    ).decode("utf-8")

    return content
def detect_technologies_from_files(
    owner,
    repo_name
):

    technologies = set()

    package_json = get_repo_file(
        owner,
        repo_name,
        "package.json"
    )

    if package_json:

      try:

        package_data = json.loads(
            package_json
        )

        dependencies = {}

        dependencies.update(
            package_data.get(
                "dependencies",
                {}
            )
        )

        dependencies.update(
            package_data.get(
                "devDependencies",
                {}
            )
        )

        for dep in dependencies:

            technologies.add(
                dep.lower()
            )

      except Exception as error:

        print(
            "Package.json parse error:",
            error
        )

    requirements = get_repo_file(
        owner,
        repo_name,
        "requirements.txt"
    )

    if requirements:

      for line in requirements.splitlines():

        line = line.strip()

        if not line:
            continue

        tech = (
            line.split("==")[0]
            .split(">=")[0]
            .split("<=")[0]
            .strip()
            .lower()
        )

        technologies.add(
            tech
        )

    return list(technologies)


def analyze_github(username):

    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(
    url,
    headers=headers
)
    print("GitHub Username:", username)
    print("GitHub API Status:", response.status_code)
    print(response.text[:500])

    repos = response.json()
    

    if not isinstance(repos, list):
        print("GitHub Error:")
        print(repos)   
        return {

        "raw_data": {

            "total_repositories": 0,
            "total_stars": 0,
            "total_forks": 0,
            "languages": {},
            "detected_technologies": [],
            "github_quality_score": 0,
            "projects": []
        },

        "scores": {

            "technical_depth": 0,
            "problem_solving": 0,
            "project_maturity": 0,
            "learning_activity": 0,
            "engineering_presence": 0
        }
    }
    repos = repos[:5]
    total_stars = 0
    total_forks = 0

    languages = {}

    detected_technologies = set()

    project_list = []

    quality_score = 0

    for repo in repos:

        stars = repo.get("stargazers_count", 0)

        forks = repo.get("forks_count", 0)

        total_stars += stars

        total_forks += forks

        language = repo.get("language")

        if language:
            languages[language] = languages.get(language, 0) + 1

        description = repo.get("description") or ""

        repo_name = repo.get("name")

        technologies = detect_technologies_from_files(
           username,
           repo_name
      )
        if language:
            technologies.append(language.lower())

        technologies = list(set(technologies))

        for tech in technologies:
            detected_technologies.add(tech)

        project_quality = 0

        if description:
            project_quality += 10

        if stars > 0:
            project_quality += stars * 2

        if forks > 0:
            project_quality += forks

        if language:
            project_quality += 5

        quality_score += project_quality

        readme = get_repo_file(
         username,
        repo_name,
        "README.md"
)

        package_json_content = get_repo_file(
    username,
    repo_name,
    "package.json"
)

        requirements_content = get_repo_file(
    username,
    repo_name,
    "requirements.txt"
)

        project_list.append({

    "name": repo.get("name"),

    "description": description,

    "stars": stars,

    "forks": forks,

    "language": language,

    "technologies": technologies,

    "quality_score": project_quality,

    "repo_url": repo.get("html_url"),

    "readme": readme,

    "package_json": package_json_content,

    "requirements": requirements_content
})

    project_list = sorted(
        project_list,
        key=lambda x: x["quality_score"],
        reverse=True
    )
    print("PROJECT COUNT:", len(project_list))

    for p in project_list[:3]:
      print(type(p))
      print(p)
    for project in project_list[:3]:

      project["ai_summary"] = (
        generate_project_summary(
            project
        )
    )

    return {

    "raw_data": {

        "total_repositories":
            len(repos),

        "total_stars":
            total_stars,

        "total_forks":
            total_forks,

        "languages":
            languages,

        "detected_technologies":
            list(
                detected_technologies
            ),

        "github_quality_score":
            quality_score,

        "projects":
            project_list[:20]
    },

    "scores": {

        "technical_depth":

            min(
                len(
                    detected_technologies
                ) * 8,
                100
            ),

        "problem_solving":

            0,

        "project_maturity":

          min(
            quality_score +
            (len(project_list) * 5),
            100
    ),

        "learning_activity":

            min(
                len(
                    detected_technologies
                ) * 5,
                100
            ),

        "engineering_presence":

            min(
                (
                    len(repos) * 3
                ) +
                total_stars +
                total_forks,
                100
            )
    }
}