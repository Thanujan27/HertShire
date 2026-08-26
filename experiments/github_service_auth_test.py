from services.github_evidence import HEADERS

import requests


response = requests.get(
    "https://api.github.com/rate_limit",
    headers=HEADERS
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