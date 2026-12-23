
from .github_service import fetch_commits

owner = "octocat"
repo = "Hello-World"

try:
    commits = fetch_commits(owner, repo)

    print("GitHub connection successful!")
    print("Total commits fetched:", len(commits))

    for commit in commits[:5]:
        print("\nCommit:", commit["message"])
        print("Author:", commit["author"])

except Exception as error:
    print("Error:", error)
