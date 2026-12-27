import os
from fnmatch import fnmatch
from time import sleep
IGNORED_FILES = [
    # Version control
    ".git",
    ".gitignore",
    ".gitattributes",
    ".svn",
    ".hg",
    ".oxlintrc.json",
    # Environment variables and secrets
    ".env",
    ".env.*",
    "*.pem",
    "*.key",
    "*.crt",
    "*.p12",
    "*.pfx",
    "secrets",
    "credentials.json",

    # Dependencies
    "node_modules",
    "vendor",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    "site-packages",

    # Build output
    "dist",
    "build",
    "out",
    "target",
    ".next",
    ".nuxt",
    ".output",
    "coverage",

    # Cache and temporary files
    ".cache",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".tox",
    ".turbo",
    ".parcel-cache",
    ".vite",
    "tmp",
    "temp",

    # IDE and editor settings
    ".idea",
    ".vscode",
    ".fleet",
    "*.swp",
    "*.swo",
    "*~",

    # Operating system files
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",

    # Logs
    "logs",
    "*.log",

    # Test artifacts and reports
    "test-results",
    "playwright-report",
    "htmlcov",

    # Framework-generated files
    ".angular",
    ".svelte-kit",
    ".serverless",
    ".terraform",

    # Large or generated assets
    "uploads",
    "media",
]
IGNORED_PATTERNS = [
    ".env",
    ".env.*",
    "*.log",
    "*.pyc",
    "*.lock.tmp",
]

def scanDirectory(project_path: str) -> dict:
    project_path = os.path.abspath(project_path)

    if not os.path.isdir(project_path):
        raise ValueError(f"Invalid project directory: {project_path}")

    scanned_files = []
    ignored_files = []

    for root, dirs, files in os.walk(project_path):
        # Prevent os.walk from entering ignored directories.
        ignored_dirs = [
            directory for directory in dirs
            if directory in IGNORED_FILES
        ]

        ignored_files.extend(
            os.path.join(root, directory)
            for directory in ignored_dirs
        )

        dirs[:] = [
            directory for directory in dirs
            if directory not in IGNORED_FILES
        ]

        for filename in files:
            file_path = os.path.join(root, filename)

            if (
                filename in IGNORED_FILES
                or any(fnmatch(filename, pattern) for pattern in IGNORED_PATTERNS)
            ):
                ignored_files.append(file_path)
                continue

            scanned_files.append(file_path)
    return scanned_files




def projectScanner(inputPath:list):
    
    if(len(inputPath)==1):
                print("file path required")
                return
    if(len(inputPath)>2):
        print("One argument is accepted")
        return
    path = inputPath[1]
    print("Scanning the files ........")
    sleep(3)
    return scanDirectory(project_path=path)
        
        



