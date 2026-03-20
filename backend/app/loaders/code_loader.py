import os
from app.utils.file_utils import should_ignore

SUPPORTED_EXTENSIONS = [
    ".py",
    ".js",
    ".ts",
    ".go",
    ".java"
]

SENSITIVE_KEYWORDS = [
    "API_KEY",
    "TOKEN",
    "SECRET",
    "PASSWORD"
]


def clean_sensitive_data(content: str):
    lines = content.split("\n")

    cleaned = []

    for line in lines:
        if any(keyword in line.upper() for keyword in SENSITIVE_KEYWORDS):
            continue
        cleaned.append(line)

    return "\n".join(cleaned)

def load_code_files(repo_path: str):
    """
    Load all relevant code files from repo
    """

    code_files = []

    for root, dirs, files in os.walk(repo_path):

        # remove ignored directories
        dirs[:] = [d for d in dirs if not should_ignore(d)]

        for file in files:

            if any(file.endswith(ext) for ext in SUPPORTED_EXTENSIONS):

                file_path = os.path.join(root, file)

                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                        content = clean_sensitive_data(content)

                    code_files.append({
                        "path": file_path,
                        "content": content
                    })

                except Exception as e:
                    print(f"Error reading {file_path}: {e}")

    return code_files