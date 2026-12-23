
import requests

def fetch_commits(owner, repo):

    url = f"https://api.github.com/repos/{owner}/{repo}/commits"

    response = requests.get(
        url,
        headers={"Accept": "application/vnd.github+json"},
        params={"per_page": 20},
        timeout=15
    )

    if response.status_code == 404:
        raise ValueError("Repository not found or not publicly accessible.")

    response.raise_for_status()

    commits = response.json()

    results = []

    for commit in commits:
        results.append({
            "sha": commit["sha"],
            "message": commit["commit"]["message"],
            "author": commit["commit"]["author"]["name"],
            "date": commit["commit"]["author"]["date"]
        })

    return results
