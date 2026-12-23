from .release_notes import generate_release_notes

sample_commits = [
    {
        "message": "Added user login feature",
        "category": "Feature"
    },
    {
        "message": "Fixed login validation error",
        "category": "Bug Fix"
    },
    {
        "message": "Improved dashboard performance",
        "category": "Improvement"
    }
]

try:
    notes = generate_release_notes(sample_commits)

    print("\n===== AI GENERATED RELEASE NOTES =====\n")
    print(notes)

except Exception as error:
    print("Error:", error)