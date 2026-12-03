
from pathlib import Path

# Discussion template directory
TEMPLATE_DIR = Path(".github/DISCUSSION_TEMPLATE")

# Templates to keep
KEEP_FILES = {
    "announcements.yml",
    "general.yml",
    "help-questions.yml",
    "bug-reports.yml",
    "ideas-suggestions.yml",
    "testing-feedback.yml",
    "show-and-tell.yml",
    "project-collaboration.yml",
}


def main():
    if not TEMPLATE_DIR.exists():
        print(f"Directory not found: {TEMPLATE_DIR}")
        return

    deleted = []

    for file in TEMPLATE_DIR.glob("*.yml"):
        if file.name not in KEEP_FILES:
            file.unlink()
            deleted.append(file.name)

    print(f"Kept {len(KEEP_FILES)} selected templates.")

    if deleted:
        print("\nDeleted files:")
        for name in deleted:
            print(f" - {name}")
    else:
        print("\nNo unnecessary YAML files found.")


if __name__ == "__main__":
    main()
