import instaloader
import re


def extract_username(instagram_url):

    match = re.search(
        r"instagram\.com/([^/?]+)",
        instagram_url
    )

    if match:
        return match.group(1)

    return instagram_url.strip()


def analyze_instagram(
    instagram_url
):

    try:

        username = extract_username(
            instagram_url
        )

        loader = (
            instaloader.Instaloader()
        )

        profile = (
            instaloader.Profile
            .from_username(
                loader.context,
                username
            )
        )

        return {

            "username":
                username,

            "bio":
                profile.biography,

            "followers":
                profile.followers,

            "following":
                profile.followees,

            "posts":
                profile.mediacount,

            "is_private":
                profile.is_private

        }

    except Exception as e:

        print(
            "Instagram Error:",
            e
        )

        return {

            "username": "",

            "bio": "",

            "followers": 0,

            "following": 0,

            "posts": 0,

            "is_private": None
        }