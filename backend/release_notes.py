from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_release_notes(commits):

    commit_text = "\n".join(
        [
            f"- [{commit['category']}] {commit['message']}"
            for commit in commits
        ]
    )

    prompt = f"""
    You are a professional software release note generator.

    Analyze the following GitHub commits and generate
    clear, professional release notes.

    Organize them into:
    1. New Features
    2. Bug Fixes
    3. Improvements
    4. Documentation

    Keep the language simple and professional.

    Commits:
    {commit_text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text