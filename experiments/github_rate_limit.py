import os

import requests

from dotenv import load_dotenv


load_dotenv()


token = os.getenv(
    "GITHUB_TOKEN"
)


headers = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2026-03-10"
}


if token:

    headers["Authorization"] = (
        f"Bearer {token}"
    )


response = requests.get(
    "https://api.github.com/rate_limit",
    headers=headers
)


print(
    "Status:",
    response.status_code
)


data = response.json()

core = data["resources"]["core"]


print(
    "Limit:",
    core["limit"]
)

print(
    "Remaining:",
    core["remaining"]
)

print(
    "Reset:",
    core["reset"]
)