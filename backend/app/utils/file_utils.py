IGNORE_DIRS = [
    "node_modules",
    ".git",
    "dist",
    "build",
    "venv",
    "__pycache__"
]


def should_ignore(folder_name: str):
    return folder_name in IGNORE_DIRS