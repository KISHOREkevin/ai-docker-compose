
from pathlib import Path
import re


IGNORED_DIRECTORIES = {
    "node_modules",
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
    "coverage",
}

SOURCE_EXTENSIONS = {
    ".js", ".cjs", ".mjs", ".jsx",
    ".ts", ".cts", ".mts", ".tsx",
    ".py", ".prisma",
}

DATABASE_PATTERNS = {
    "MongoDB": {
        "clients": ["mongoose", "pymongo", "motor", "mongodb"],
        "patterns": [
            r"\bmongoose\s*\.\s*connect\s*\(",
            r"\bMongoClient\s*\(",
            r"\bAsyncIOMotorClient\s*\(",
            r"\bmongodb(?:\+srv)?://",
        ],
    },
    "PostgreSQL": {
        "clients": ["pg", "psycopg", "psycopg2", "asyncpg", "sqlalchemy"],
        "patterns": [
            r"\bpostgresql(?:\+\w+)?://",
            r"\bpostgres://",
            r"\bpg\.Pool\s*\(",
            r"\bnew\s+Pool\s*\(",
            r"\bpsycopg(?:2)?\.connect\s*\(",
            r"\basyncpg\.connect\s*\(",
            r'provider\s*=\s*["\']postgresql["\']',
        ],
    },
    "MySQL": {
        "clients": ["mysql", "mysql2", "pymysql", "mysqlclient"],
        "patterns": [
            r"\bmysql://",
            r"\bmysql2?\s*\.\s*createConnection\s*\(",
            r"\bmysql2?\s*\.\s*createPool\s*\(",
            r"\bpymysql\.connect\s*\(",
        ],
    },
    "MariaDB": {
        "clients": ["mariadb"],
        "patterns": [
            r"\bmariadb\s*\.\s*connect\s*\(",
            r"\bmariadb://",
        ],
    },
    "Redis": {
        "clients": ["redis", "ioredis"],
        "patterns": [
            r"\bredis://",
            r"\brediss://",
            r"\bcreateClient\s*\(",
            r"\bnew\s+Redis\s*\(",
        ],
    },
    "SQLite": {
        "clients": ["sqlite3", "better-sqlite3", "aiosqlite"],
        "patterns": [
            r"\bsqlite3?\s*\.\s*connect\s*\(",
            r"\bbetter-sqlite3\s*\(",
            r"\baiosqlite\.connect\s*\(",
            r"\bsqlite(?:\+\w+)?://",
        ],
    },
}

ENVIRONMENT_VARIABLE_PATTERN = re.compile(
    r"""
    process\.env\.([A-Za-z_][A-Za-z0-9_]*)
    |
    process\.env\[['"]([A-Za-z_][A-Za-z0-9_]*)['"]\]
    |
    os\.getenv\(\s*['"]([A-Za-z_][A-Za-z0-9_]*)['"]
    |
    os\.environ\[['"]([A-Za-z_][A-Za-z0-9_]*)['"]\]
    |
    env\(\s*['"]([A-Za-z_][A-Za-z0-9_]*)['"]
    """,
    re.VERBOSE,
)


def getDatabaseEnvironmentVariables(
    database: str,
    source: str,
) -> list[str]:
    patterns = {
        "MongoDB": [
            r"\bmongoose\s*\.\s*connect\s*\((.*?)\)",
            r"\bMongoClient\s*\((.*?)\)",
            r"\bAsyncIOMotorClient\s*\((.*?)\)",
        ],
        "PostgreSQL": [
            r"\bpg\s*\.\s*Pool\s*\((.*?)\)",
            r"\bnew\s+Pool\s*\((.*?)\)",
            r"\bpsycopg(?:2)?\s*\.\s*connect\s*\((.*?)\)",
            r"\basyncpg\s*\.\s*connect\s*\((.*?)\)",
        ],
        "MySQL": [
            r"\bmysql2?\s*\.\s*createConnection\s*\((.*?)\)",
            r"\bmysql2?\s*\.\s*createPool\s*\((.*?)\)",
        ],
    }

    variables = set()

    for pattern in patterns.get(database, []):
        for match in re.finditer(
            pattern,
            source,
            re.DOTALL,
        ):
            variables.update(
                getEnvironmentVariables(match.group(1))
            )

    return sorted(variables)


def getSourceFiles(applicationPath: Path) -> list[Path]:
    sourceFiles = []

    for filePath in applicationPath.rglob("*"):
        if not filePath.is_file():
            continue

        if any(
            part in IGNORED_DIRECTORIES
            for part in filePath.relative_to(applicationPath).parts
        ):
            continue

        if filePath.suffix.lower() not in SOURCE_EXTENSIONS:
            continue

        if (
            filePath.stem.lower().startswith("test")
            or filePath.stem.lower().endswith((".test", ".spec"))
            or filePath.stem.lower().startswith("scratch")
        ):
            continue

      
        sourceFiles.append(filePath)

    return sourceFiles


def getEnvironmentVariables(source: str) -> list[str]:
    variables = set()

    for match in ENVIRONMENT_VARIABLE_PATTERN.finditer(source):
        variable = next(
            (value for value in match.groups() if value),
            None,
        )

        if variable:
            variables.add(variable)

    return sorted(variables)


def getClient(database: str, dependencies: set[str]) -> str | None:
    for client in DATABASE_PATTERNS[database]["clients"]:
        if client in dependencies:
            return client

    return None


def getDatabaseName(database: str, source: str) -> str | None:
    patterns = {
        "MongoDB": [
            r"\bdbName\s*:\s*['\"]([^'\"]+)['\"]",
            r"\bdb_name\s*=\s*['\"]([^'\"]+)['\"]",
        ],
        "PostgreSQL": [
            r"\bPOSTGRES_DB\s*[:=]\s*['\"]?([A-Za-z_][A-Za-z0-9_]*)",
            r"\bDB_NAME\s*[:=]\s*['\"]?([A-Za-z_][A-Za-z0-9_]*)",
        ],
        "MySQL": [
            r"\bDB_NAME\s*[:=]\s*['\"]?([A-Za-z_][A-Za-z0-9_]*)",
        ],
        "MariaDB": [
            r"\bDB_NAME\s*[:=]\s*['\"]?([A-Za-z_][A-Za-z0-9_]*)",
        ],
    }

    for pattern in patterns.get(database, []):
        match = re.search(pattern, source, re.IGNORECASE)

        if match:
            return match.group(1)

    return None


def getSQLiteDatabasePath(source: str) -> str | None:
    patterns = [
        r"\bsqlite3?\.connect\(\s*['\"]([^'\"]+\.db|[^'\"]+\.sqlite3?|:memory:)['\"]",
        r"\baiosqlite\.connect\(\s*['\"]([^'\"]+\.db|[^'\"]+\.sqlite3?|:memory:)['\"]",
        r"\bbetter-sqlite3\s*\(\s*['\"]([^'\"]+\.db|[^'\"]+\.sqlite3?|:memory:)['\"]",
    ]

    for pattern in patterns:
        match = re.search(pattern, source, re.IGNORECASE)

        if not match:
            continue

        databasePath = match.group(1)

        if databasePath == ":memory:":
            continue

        if databasePath.startswith(("file:", "sqlite://", "sqlite:///")):
            continue

        return databasePath

    return None



def normalizeSQLiteDatabasePath(
    applicationPath: str,
    databasePath: str,
) -> str | None:
    rootPath = Path(applicationPath).resolve()
    candidatePath = Path(databasePath)

    if candidatePath.is_absolute():
        return None

    resolvedPath = (rootPath / candidatePath).resolve()

    try:
        relativePath = resolvedPath.relative_to(rootPath)
    except ValueError:
        return None

    if relativePath == Path("."):
        return None

    if resolvedPath.suffix.lower() not in {
        ".db",
        ".sqlite",
        ".sqlite3",
    }:
        return None

    return relativePath.as_posix()


def detectDatabaseConnections(
    applicationPath: str,
    dependencies: set[str] | list[str],
) -> list[dict]:
    rootPath = Path(applicationPath).resolve()
    dependencyNames = {
        dependency.lower()
        for dependency in dependencies
    }

    detections = {}

    for filePath in getSourceFiles(rootPath):
        try:
            source = filePath.read_text(
                encoding="utf-8",
                errors="ignore",
            )
        except OSError:
            continue

        for database, config in DATABASE_PATTERNS.items():
            matchedPattern = next(
                (
                    pattern
                    for pattern in config["patterns"]
                    if re.search(pattern, source, re.IGNORECASE)
                ),
                None,
            )

            if not matchedPattern:
                continue

            # Avoid treating a generic Redis createClient() call as
            # proof of Redis unless a Redis client dependency exists.
            client = getClient(database, dependencyNames)

            if database == "Redis" and not client:
                continue

            # SQLAlchemy alone does not identify which database is used.
            # Require database-specific evidence, such as a PostgreSQL URI.
            if database == "PostgreSQL" and not client:
                client = "connection-string"

            relativePath = filePath.relative_to(rootPath).as_posix()

            evidenceMatch = re.search(
                matchedPattern,
                source,
                re.IGNORECASE,
            )

            evidence = (
                evidenceMatch.group(0)
                if evidenceMatch
                else matchedPattern
            )

            environmentVariables = getDatabaseEnvironmentVariables(database,source)
            databaseName = getDatabaseName(database, source)
            databasePath = None

            if database == "SQLite":
                detectedPath = getSQLiteDatabasePath(source)

                if detectedPath:
                    databasePath = normalizeSQLiteDatabasePath(
                        applicationPath,
                        detectedPath,
                    )
            if database not in detections:
                detections[database] = {
                    "type": database,
                    "client": client or "unknown",
                    "environment_variables": [],
                    "database_name": None,
                    "database_path": None,
                    "evidence": [],
                }

            detection = detections[database]

            detection["environment_variables"] = sorted(
                set(detection["environment_variables"])
                | set(environmentVariables)
            )

            if databaseName and not detection["database_name"]:
                detection["database_name"] = databaseName

            if databasePath and not detection.get("database_path"):
                detection["database_path"] = databasePath

            evidenceEntry = {
                "file": relativePath,
                "reason": evidence,
            }

            if evidenceEntry not in detection["evidence"]:
                detection["evidence"].append(evidenceEntry)

    return list(detections.values())
