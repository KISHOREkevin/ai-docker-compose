from pathlib import Path
from .databaseDetector import detectDatabaseConnections

EXTENSION_LIST = {
    # JavaScript ecosystem
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".mjs": "JavaScript",
    ".cjs": "JavaScript",

    # TypeScript ecosystem
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".mts": "TypeScript",
    ".cts": "TypeScript",

    # Python
    ".py": "Python",
    ".pyw": "Python",
    ".pyx": "Python",

    # Web development
    ".html": "HTML",
    ".htm": "HTML",
    ".css": "CSS",
    ".scss": "SCSS",
    ".sass": "Sass",
    ".less": "Less",

    # Java and JVM
    ".java": "Java",
    ".kt": "Kotlin",
    ".kts": "Kotlin",
    ".scala": "Scala",
    ".groovy": "Groovy",

    # C and C++
    ".c": "C",
    ".h": "C/C++ Header",
    ".cc": "C++",
    ".cpp": "C++",
    ".cxx": "C++",
    ".hh": "C++ Header",
    ".hpp": "C++ Header",
    ".hxx": "C++ Header",

    # C# and .NET
    ".cs": "C#",
    ".fs": "F#",
    ".fsx": "F#",
    ".vb": "Visual Basic",

    # Go
    ".go": "Go",

    # Rust
    ".rs": "Rust",

    # PHP
    ".php": "PHP",
    ".phtml": "PHP",

    # Ruby
    ".rb": "Ruby",
    ".rake": "Ruby",

    # Swift and Apple development
    ".swift": "Swift",
    ".m": "Objective-C",
    ".mm": "Objective-C++",

    # Mobile development
    ".dart": "Dart",

    # Data science and statistical computing
    ".r": "R",
    ".R": "R",
    ".jl": "Julia",

    # Shell scripting
    ".sh": "Shell",
    ".bash": "Bash",
    ".zsh": "Zsh",
    ".fish": "Fish",

    # Functional programming
    ".ex": "Elixir",
    ".exs": "Elixir",
    ".erl": "Erlang",
    ".hs": "Haskell",
    ".lhs": "Haskell",
    ".clj": "Clojure",
    ".cljs": "ClojureScript",
    ".cljc": "Clojure",

    # Other languages
    ".lua": "Lua",
    ".pl": "Perl",
    ".pm": "Perl",
    ".scala": "Scala",
    ".sol": "Solidity",
    ".sql": "SQL",
    ".ipynb": "Jupyter Notebook",
    ".proto": "Protocol Buffers",

}

CONFIG_EXTENSION_LIST = {
    # JSON
    ".json": "JSON",
    ".jsonc": "JSON with Comments",
    ".json5": "JSON5",

    # YAML
    ".yml": "YAML",
    ".yaml": "YAML",

    # TOML
    ".toml": "TOML",

    # XML
    ".xml": "XML",
    ".xsd": "XML Schema",
    ".xsl": "XSLT",
    ".xslt": "XSLT",

    # INI and properties
    ".ini": "INI",
    ".cfg": "Configuration",
    ".conf": "Configuration",
    ".config": "Configuration",
    ".properties": "Properties",
    ".prop": "Properties",

    # Environment configuration
    ".env": "Environment Variables",
    ".example": "Example Configuration",
    ".sample": "Sample Configuration",

    # Docker and containers
    ".dockerignore": "Docker Ignore",
    ".containerignore": "Container Ignore",
    ".container": "Container Configuration",

    # Kubernetes and Helm
    ".helmignore": "Helm Ignore",
    ".tpl": "Template",
    ".kubeconfig": "Kubernetes Configuration",

    # Infrastructure as Code
    ".tf": "Terraform",
    ".tfvars": "Terraform Variables",
    ".hcl": "HCL",
    ".nomad": "Nomad Configuration",

    # Database and ORM configuration
    ".prisma": "Prisma Schema",
    ".sql": "SQL",
    ".dbml": "Database Markup Language",

    # GraphQL
    ".graphql": "GraphQL Schema",
    ".gql": "GraphQL Schema",

    # Build and dependency configuration
    ".gradle": "Gradle",
    ".mk": "Makefile Configuration",
    ".cmake": "CMake",
    ".lock": "Lockfile",

    # Editor configuration
    ".editorconfig": "EditorConfig",
    ".prettierrc": "Prettier Configuration",
    ".eslintrc": "ESLint Configuration",
    ".babelrc": "Babel Configuration",

    # Web server and proxy
    ".nginx": "Nginx Configuration",
    ".service": "Systemd Service",
    ".socket": "Systemd Socket",

    # Certificate and key formats
    ".pem": "PEM Certificate or Key",
    ".crt": "Certificate",
    ".cer": "Certificate",
    ".key": "Private Key",
    ".p12": "PKCS#12 Certificate",
    ".pfx": "PKCS#12 Certificate",
}

CONFIG_FILENAME_LIST = {
    # Application manifests
    "package.json": "Node.js Manifest",
    "package-lock.json": "npm Lockfile",
    "pnpm-lock.yaml": "pnpm Lockfile",
    "yarn.lock": "Yarn Lockfile",
    "pyproject.toml": "Python Project Configuration",
    "requirements.txt": "Python Dependencies",
    "Pipfile": "Pipenv Manifest",
    "Pipfile.lock": "Pipenv Lockfile",
    "uv.lock": "uv Lockfile",
    "poetry.lock": "Poetry Lockfile",
    "Cargo.toml": "Rust Manifest",
    "Cargo.lock": "Rust Lockfile",
    "go.mod": "Go Module",
    "go.sum": "Go Checksums",
    "pom.xml": "Maven Configuration",
    "build.gradle": "Gradle Configuration",
    "build.gradle.kts": "Gradle Kotlin Configuration",

    # Docker
    "Dockerfile": "Dockerfile",
    "docker-compose.yml": "Docker Compose",
    "docker-compose.yaml": "Docker Compose",
    "compose.yml": "Docker Compose",
    "compose.yaml": "Docker Compose",
    ".dockerignore": "Docker Ignore",

    # Environment and application
    ".env": "Environment Variables",
    ".env.example": "Environment Example",
    ".env.sample": "Environment Sample",
    ".env.development": "Development Environment",
    ".env.production": "Production Environment",

    # Other infrastructure
    "Makefile": "Makefile",
    "Jenkinsfile": "Jenkins Pipeline",
    "Procfile": "Process Configuration",
    "Caddyfile": "Caddy Configuration",
    "nginx.conf": "Nginx Configuration",
    "alembic.ini": "Alembic Configuration",
    "prisma.schema": "Prisma Schema",
}

DEPENDENCIES_LIST = {
    "frontend": [
        # Frameworks and libraries
        "react",
        "react-dom",
        "vue",
        "nuxt",
        "angular",
        "svelte",
        "next",
        "vite",

        # Styling
        "tailwindcss",
        "bootstrap",
        "sass",
        "postcss",

        # State management
        "redux",
        "@reduxjs/toolkit",
        "zustand",
        "pinia",

        # Routing
        "react-router",
        "react-router-dom",
    ],
    "backend": [
        # Node.js frameworks
        "express",
        "fastify",
        "koa",
        "hono",
        "nestjs",
        "@nestjs/core",
        "hapi",

        # Python frameworks
        "fastapi",
        "django",
        "flask",
        "starlette",

        # Other backend ecosystems
        "spring-boot",
        "gin",
        "gin-gonic/gin",
        "actix-web",
        "axum",

        # Databases and ORMs
        "sequelize",
        "prisma",
        "@prisma/client",
        "typeorm",
        "drizzle-orm",
        "sqlalchemy",
        "tortoise-orm",
        "mongoose",
        "pymongo",
        "psycopg",
        "psycopg2",
        "pg",
        "mysql2",
        "redis",
        "ioredis",

        # Messaging and background jobs
        "kafkajs",
        "amqplib",
        "bullmq",
        "celery",
    ],
    "shared": [
        # Validation and schemas
        "zod",
        "joi",
        "yup",
        "pydantic",

        # Authentication and security
        "jsonwebtoken",
        "jose",
        "bcrypt",
        "bcryptjs",
        "argon2",

        # HTTP and utilities
        "axios",
        "undici",
        "lodash",

        # Logging and observability
        "winston",
        "pino",
        "prom-client",
        "opentelemetry-api",
    ],
    "configs": [
        # JavaScript / TypeScript manifests
        "package.json",
        "package-lock.json",
        "pnpm-lock.yaml",
        "yarn.lock",
        "bun.lock",
        "bun.lockb",
        "tsconfig.json",

        # Python manifests
        "pyproject.toml",
        "requirements.txt",
        "Pipfile",
        "Pipfile.lock",
        "poetry.lock",
        "uv.lock",

        # Other language manifests
        "Cargo.toml",
        "Cargo.lock",
        "go.mod",
        "go.sum",
        "pom.xml",
        "build.gradle",
        "build.gradle.kts",

        # Application and environment configuration
        ".env",
        ".env.example",
        "config.json",
        "config.yaml",
        "config.yml",

        # Container configuration
        "Dockerfile",
        "docker-compose.yml",
        "docker-compose.yaml",
        "compose.yml",
        "compose.yaml",
        ".dockerignore",
    ],
    "databases": [
        # SQL databases
        "postgres",
        "postgresql",
        "mysql",
        "mariadb",
        "sqlite",
        "mssql",
        "oracledb",

        # NoSQL databases
        "mongodb",
        "mongoose",
        "pymongo",
        "motor",
        "couchdb",
        "cassandra",
        "scylla-driver",
        "dynamodb",
        "@aws-sdk/client-dynamodb",

        # Database drivers and ORMs
        "pg",
        "mysql2",
        "psycopg",
        "psycopg2",
        "asyncpg",
        "sqlite3",
        "better-sqlite3",
        "sequelize",
        "prisma",
        "@prisma/client",
        "typeorm",
        "drizzle-orm",
        "knex",
        "sqlalchemy",
        "tortoise-orm",
        "peewee",

        # Caching and key-value stores
        "redis",
        "ioredis",
        "keyv",
        "memcached",

        # Search and analytics databases
        "elasticsearch",
        "@elastic/elasticsearch",
        "opensearch",
        "meilisearch",
        "clickhouse",
        "@clickhouse/client",
        "influxdb-client",
        "neo4j-driver",
        "arangodb",
    ]
}


def detectProjectFiles(projectFiles:list):
    usedLanguages = set()
    packageManagerFileList =set()
    manifestFiles = set()
    for filepath in projectFiles:
        file = Path(filepath)
        filename = file.name
        extension  = file.suffix
        if extension in EXTENSION_LIST :
            usedLanguages.add(EXTENSION_LIST[extension])

        if extension in CONFIG_EXTENSION_LIST and filename not in CONFIG_FILENAME_LIST:
            packageManagerFileList.add(CONFIG_EXTENSION_LIST[extension])

        if filename in CONFIG_FILENAME_LIST:
            manifestFiles.add(file)
            packageManagerFileList.add(CONFIG_FILENAME_LIST[filename])
    return usedLanguages, packageManagerFileList, manifestFiles


def extractDependencies(manifestFiles:set):
    dependencies = set()
    dependencySources = dict()
    for mainfestFile in manifestFiles:
            if mainfestFile.name == "package.json":
                with open(mainfestFile,"r",encoding="utf-8") as file:
                    import json
                    data = json.load(file)
                    packages = data.get("dependencies",{})
                    devPackages = data.get("devDependencies",{})
                    dependencies.update(packages.keys())
                    dependencies.update(devPackages.keys())
                    for dependency in packages.keys() | devPackages.keys():
                        dependencySources.setdefault(dependency, []).append(str(mainfestFile))
                    

            elif mainfestFile.name == "pyproject.toml":
                with open(mainfestFile,"rb") as file:
                    import tomllib
                    data = tomllib.load(file)
                    packages = data.get("dependencies",{})
                    dependencies.update(packages.keys())
                    for dependency in packages.keys():
                         dependencySources.setdefault(dependency,[]).append(str(mainfestFile))

            elif mainfestFile.name == "requirements.txt":
                with open(mainfestFile,"r",encoding="utf-8") as file:
                    for line in file:
                        line= line.strip()
                        if line and not line.startswith("#"):
                            dependency = line.split("==")[0].split(">=")[0].split("<=")[0]
                            dependencies.add(dependency.strip())
                            dependencySources.setdefault(dependency.strip(),[]).append(str(mainfestFile))
    
    return dependencies,dependencySources


def detectDatabases(dependencies: set, dependencySources: dict):
    databaseMap = {
        "PostgreSQL": [
            "postgres", "postgresql", "pg", "psycopg",
            "psycopg2", "asyncpg"
        ],
        "MySQL": ["mysql", "mysql2", "mariadb"],
        "SQLite": ["sqlite", "sqlite3", "better-sqlite3"],
        "MongoDB": ["mongodb", "mongoose", "pymongo", "motor"],
        "Redis": ["redis", "ioredis"],
    }

    databases = []

    for databaseName, databaseDependencies in databaseMap.items():
        evidence = []

        for dependency in dependencies:
            if dependency in databaseDependencies:
                for filepath in dependencySources.get(dependency, []):
                    evidence.append({
                        "file": filepath,
                        "reason": f"{dependency} dependency detected"
                    })

        if evidence:
            databases.append({
                "name": databaseName,
                "evidence": evidence
            })

    return databases


def detectApplicationTypes(dependencies: set, dependencySources: dict):
    applicationTypes = []

    for applicationType in ["frontend", "backend"]:
        evidence = []

        for dependency in dependencies:
            if dependency in DEPENDENCIES_LIST[applicationType]:
                for filepath in dependencySources.get(dependency, []):
                    evidence.append({
                        "file": filepath,
                        "reason": f"{dependency} dependency detected"
                    })

    
        if evidence:
            applicationTypes.append({
                "name": applicationType.capitalize(),
                "evidence": evidence
            })

    return applicationTypes

def extractBuildScripts(manifestFiles:set):
    scripts = dict()
    for manifestFile in manifestFiles:
        if manifestFile.name == "package.json":
            with open(manifestFile, "r", encoding="utf-8") as file:
                import json
                data = json.load(file)
                projectName = data.get("name") or manifestFile.parent.name
                scripts[projectName] = data.get("scripts", {})

        if manifestFile.name == "pyproject.toml":
            with open(manifestFile, "rb") as file:
                import tomllib
                data = tomllib.load(file)
                projectData = data.get("project", {})
                projectName = projectData.get("name") or manifestFile.parent.name
                scripts[projectName] = projectData.get("scripts", {})
    return scripts

def detectApplications(manifestFiles: set):
    import json
    import tomllib

    applications = {}

    for manifestFile in manifestFiles:
        projectName = manifestFile.parent.name
        dependencies = set()
        scripts = {}
        frameworks = set()
        databases = set()
        applicationType = "Unknown"

        if manifestFile.name == "package.json":
            with open(manifestFile, "r", encoding="utf-8") as file:
                data = json.load(file)

            projectName = data.get("name") or projectName

            dependencies = (
                set(data.get("dependencies", {}).keys())
                | set(data.get("devDependencies", {}).keys())
            )

            scripts = data.get("scripts", {})

            if "express" in dependencies or "fastify" in dependencies:
                applicationType = "Backend"

                if "express" in dependencies:
                    frameworks.add("Express")
                if "fastify" in dependencies:
                    frameworks.add("Fastify")

            if "next" in dependencies:
                applicationType = "Frontend"
                frameworks.add("Next.js")

            if "react" in dependencies:
                applicationType = "Frontend"
                frameworks.add("React")

            if "vite" in dependencies:
                frameworks.add("Vite")
                if applicationType == "Unknown":
                    applicationType = "Frontend"

            if "mongoose" in dependencies:
                databases.add("MongoDB")
            if "pg" in dependencies or "postgres" in dependencies:
                databases.add("PostgreSQL")
            if "mysql2" in dependencies:
                databases.add("MySQL")
            if "redis" in dependencies:
                databases.add("Redis")

        elif manifestFile.name == "pyproject.toml":
            with open(manifestFile, "rb") as file:
                data = tomllib.load(file)

            projectData = data.get("project", {})
            projectName = projectData.get("name") or projectName

            # PEP 621 dependencies are strings, not dictionary keys.
            dependencies = {
                dependency.split("[")[0].split(">=")[0].split("==")[0]
                .split("<=")[0].split("~=")[0].split("!=")[0]
                .strip().lower().replace("_", "-")
                for dependency in projectData.get("dependencies", [])
            }

            # Also collect dependencies declared by Poetry projects.
            poetryData = data.get("tool", {}).get("poetry", {})
            for dependency in poetryData.get("dependencies", {}):
                if dependency.lower() != "python":
                    dependencies.add(dependency.lower().replace("_", "-"))

            if "fastapi" in dependencies:
                applicationType = "Backend"
                frameworks.add("FastAPI")

            if "flask" in dependencies:
                applicationType = "Backend"
                frameworks.add("Flask")

            if "django" in dependencies:
                applicationType = "Backend"
                frameworks.add("Django")

            if dependencies.intersection(
                {"psycopg", "psycopg2", "asyncpg", "postgres", "postgresql"}
            ):
                databases.add("PostgreSQL")

            if dependencies.intersection({"pymongo", "motor"}):
                databases.add("MongoDB")
            if dependencies.intersection({"sqlite3", "better-sqlite3", "aiosqlite"}):
                databases.add("SQLite")
            if "redis" in dependencies:
                databases.add("Redis")

            # PEP 621 project.scripts are CLI entry points,
            # not development commands like npm scripts.
            scripts = projectData.get("scripts", {})

            # Poetry scripts are also entry points.
            scripts.update(poetryData.get("scripts", {}))

        else:
            continue
        runtimeInfo = detectRuntime(
            str(manifestFile.parent),
            sorted(frameworks)
        )
        databaseConnections = detectDatabaseConnections(
            str(manifestFile.parent),
            dependencies,
        )
        databases.update(
            connection["type"]
            for connection in databaseConnections
        )
        applications[projectName] = {
            "path": str(manifestFile.parent),
            "type": applicationType,
            "frameworks": sorted(frameworks),
            "databases": sorted(databases),
            "dependencies": sorted(dependencies),
            "scripts": scripts,
            "runtime_info":runtimeInfo,
            "database_connections": databaseConnections,
        }

    return applications



import json
import re
from pathlib import Path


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
    ".turbo",
}


SOURCE_EXTENSIONS = {
    ".js", ".cjs", ".mjs", ".jsx",
    ".ts", ".cts", ".mts", ".tsx",
    ".py",
}


def isValidPort(value):
    """Return whether a value is a valid TCP port."""
    try:
        port = int(value)
        return 1 <= port <= 65535
    except (ValueError, TypeError):
        return False


def detectRuntime(applicationPath: str, frameworks: list) -> dict:
    applicationPath = Path(applicationPath)

    result = {
        "runtime": None,
        "port": None,
        "port_source": None,
        "port_evidence": None,
        "port_kind": None,
        "default_port": None,
        "confidence": "unknown",
        "status": "partial",
    }

    if not applicationPath.is_dir():
        result["status"] = "invalid_path"
        return result

    # --------------------------------------------------
    # 1. Collect source files, ignoring generated folders
    # --------------------------------------------------
    sourceFiles = []

    for filepath in applicationPath.rglob("*"):
        if not filepath.is_file():
            continue

        relativePath = filepath.relative_to(applicationPath)

        if any(
            part in IGNORED_DIRECTORIES
            for part in relativePath.parts
        ):
            continue

        if filepath.suffix.lower() in SOURCE_EXTENSIONS:
            sourceFiles.append(filepath)

    # --------------------------------------------------
    # 2. Detect runtime
    # --------------------------------------------------
    hasNodeFiles = any(
        filepath.suffix.lower() in {
            ".js", ".cjs", ".mjs", ".jsx",
            ".ts", ".cts", ".mts", ".tsx",
        }
        for filepath in sourceFiles
    )

    hasPythonFiles = any(
        filepath.suffix.lower() == ".py"
        for filepath in sourceFiles
    )

    if "FastAPI" in frameworks or "Flask" in frameworks or "Django" in frameworks:
        result["runtime"] = "Python"
    elif hasNodeFiles:
        result["runtime"] = "Node.js"
    elif hasPythonFiles:
        result["runtime"] = "Python"

    # --------------------------------------------------
    # 3. Helper to record a detected port
    # --------------------------------------------------
    def setPort(port, source, evidence, kind, confidence):
        if not isValidPort(port):
            return False

        result.update({
            "port": int(port),
            "port_source": str(source),
            "port_evidence": evidence,
            "port_kind": kind,
            "confidence": confidence,
            "status": "detected",
        })
        return True

    # --------------------------------------------------
    # 4. Read package.json and inspect run scripts
    # --------------------------------------------------
    packageFile = applicationPath / "package.json"
    packageData = {}

    if packageFile.is_file():
        try:
            packageData = json.loads(
                packageFile.read_text(encoding="utf-8")
            )
        except (OSError, json.JSONDecodeError):
            packageData = {}

    scripts = packageData.get("scripts", {})

    # Look for explicit port flags in scripts.
    # Examples:
    # vite --port 5174
    # next dev -p 3001
    # next start --port=3002
    for scriptName, command in scripts.items():
        if not isinstance(command, str):
            continue

        match = re.search(
            r"(?:--port(?:=|\s+)|(?<!\w)-p\s+)(\d{1,5})\b",
            command,
        )

        if match:
            port = int(match.group(1))

            if isValidPort(port):
                if setPort(
                    port,
                    packageFile,
                    f"script '{scriptName}': {command}",
                    "script",
                    "high",
                ):
                    break

    if result["port"] is not None:
        return result

    # --------------------------------------------------
    # 5. Inspect .env files for PORT
    # --------------------------------------------------
    envFiles = [
        applicationPath / ".env",
        applicationPath / ".env.local",
        applicationPath / ".env.development",
        applicationPath / ".env.production",
    ]

    for envFile in envFiles:
        if not envFile.is_file():
            continue

        try:
            content = envFile.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue

        for line in content.splitlines():
            match = re.match(
                r"^\s*(?:export\s+)?PORT\s*=\s*[\"']?(\d{1,5})[\"']?\s*$",
                line,
            )

            if match and setPort(
                match.group(1),
                envFile,
                "PORT variable configured in environment file",
                "environment",
                "high",
            ):
                return result

    # --------------------------------------------------
    # 6. Read source files
    # --------------------------------------------------
    import tokenize
    import io
    sourceContents = []

    for filepath in sourceFiles:
        try:
            content = filepath.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue

        if filepath.suffix.lower() == ".py":
            try:
                tokens = tokenize.generate_tokens(
                    io.StringIO(content).readline
                )

                content = tokenize.untokenize(
                    token
                    for token in tokens
                    if token.type != tokenize.COMMENT
                )
            except (tokenize.TokenError, IndentationError):
                continue

        sourceContents.append((filepath, content))
    # --------------------------------------------------
    # 7. Detect ports from framework configuration
    # --------------------------------------------------
    for filepath, content in sourceContents:
        filename = filepath.name.lower()

        isViteConfig = (
            filename.startswith("vite.config.")
            or filename == "vite.config"
        )

        if isViteConfig:
            match = re.search(
                r"\bport\s*:\s*(\d{1,5})\b",
                content,
            )

            if match and setPort(
                match.group(1),
                filepath,
                match.group(0),
                "configuration",
                "high",
            ):
                return result


    # --------------------------------------------------
    # 8. Detect direct port literals in server code
    # --------------------------------------------------
    directPatterns = [
        # app.listen(5000)
        re.compile(
            r"\.listen\s*\(\s*(\d{1,5})\s*(?=,|\))"
        ),

        # uvicorn.run(app, port=8000)
        # app.run(port=5000)
        re.compile(
            r"\b(?:uvicorn\.run|app\.run)\s*\("
            r"[^)]*?\bport\s*=\s*[\"']?(\d{1,5})\b"
        ),
    ]

    for filepath, content in sourceContents:
        for pattern in directPatterns:
            match = pattern.search(content)

            if match and setPort(
                match.group(1),
                filepath,
                match.group(0).strip(),
                "source",
                "high",
            ):
                return result

    # --------------------------------------------------
    # 9. Trace variables passed to server startup
    # --------------------------------------------------
    for filepath, content in sourceContents:

        # Match app.listen(PORT), server.listen(PORT), etc.
        # Also supports app.listen(process.env.PORT || 5000).

        listenMatches = re.finditer(
            r"\.(?:listen)\s*\(\s*"
            r"(process\.env(?:\.PORT|\[['\"]PORT['\"]\])"
            r"|[A-Za-z_$][\w$]*|\d{1,5})",
            content,
        )

        for listenMatch in listenMatches:
            portExpression = listenMatch.group(1)

            # Case 1: A numeric port is passed directly.
            if portExpression.isdigit():
                if setPort(
                    int(portExpression),
                    filepath,
                    f".listen({portExpression})",
                    "source",
                    "high",
                ):
                    return result

            # Case 2: The port is read directly from the environment.
            elif portExpression.startswith("process.env"):
                continue

            # Case 3: A variable is passed to listen().
            else:
                assignmentPattern = re.compile(
                    rf"\b(?:const|let|var)\s+"
                    rf"{re.escape(portExpression)}\s*=\s*"
                    rf"(?:process\.env(?:\.PORT|\[['\"]PORT['\"]\])"
                    rf"\s*\|\|\s*)?"
                    rf"[\"']?(\d{{1,5}})[\"']?\b"
                )

                assignmentMatch = assignmentPattern.search(content)

                if assignmentMatch and setPort(
                    int(assignmentMatch.group(1)),
                    filepath,
                    f"{portExpression} = {assignmentMatch.group(1)}",
                    "source",
                    "high",
                ):
                    return result

   

   
    # --------------------------------------------------
    # 10. Supply framework defaults separately
    # --------------------------------------------------
    frameworkDefaults = {
        "Express": 3000,
        "Fastify": 3000,
        "Vite": 5173,
        "Next.js": 3000,
        "FastAPI": 8000,
        "Flask": 5000,
        "Django": 8000,
    }

    for framework in frameworks:
        if framework in frameworkDefaults:
            result["default_port"] = frameworkDefaults[framework]
            break

    # A default is only a fallback hint, not a detected port.
    if result["runtime"] is not None:
        if result["default_port"] is not None:
            result["status"] = "runtime_detected_default_available"
        else:
            result["status"] = "runtime_detected_port_unknown"

    return result


def projectAnalyser(projectFiles:list):
    
    usedLanguages, packageManagerFileList, manifestFiles  = detectProjectFiles(projectFiles)
    dependencies,dependencySources = extractDependencies(manifestFiles)
    databases = detectDatabases(dependencies,dependencySources)
    applicationTypes = detectApplicationTypes(dependencies,dependencySources)
    scripts = extractBuildScripts(manifestFiles)
    applications = detectApplications(manifestFiles)
    
    result = {
        "languages":list(usedLanguages),
        "configs":list(packageManagerFileList),
        "dependencies":list(dependencies),
        "databases":databases,
        "application_types":list(applicationTypes),
        "scripts":scripts,
        "applications":applications
    }
   
    return result


    



    