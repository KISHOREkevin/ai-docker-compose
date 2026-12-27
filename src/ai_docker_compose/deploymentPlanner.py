
from pathlib import Path

def normalizeDatabaseName(database: str) -> str:
    normalizedName = database.lower().replace("_", "").replace("-", "")

    aliases = {
        "mongo": "MongoDB",
        "mongodb": "MongoDB",
        "mongoose": "MongoDB",
        "postgres": "PostgreSQL",
        "postgresql": "PostgreSQL",
        "psql": "PostgreSQL",
        "mysql": "MySQL",
        "mariadb": "MariaDB",
        "redis": "Redis",
        "sqlite": "SQLite",
    }

    return aliases.get(normalizedName, database)
def detectPythonApplicationType(applicationPath: str) -> str:
    projectPath = Path(applicationPath)

    for filePath in projectPath.rglob("*.py"):
        if any(
            part in {
                ".venv",
                "venv",
                "__pycache__",
                "site-packages",
            }
            for part in filePath.parts
        ):
            continue

        try:
            content = filePath.read_text(
                encoding="utf-8",
                errors="ignore",
            )
        except OSError:
            continue

        if "FastAPI(" in content:
            return "Backend"

        if "Flask(" in content:
            return "Backend"

        if "django" in content.lower() and "urlpatterns" in content:
            return "Backend"
    
    return "CLI"
    

def detectPackageManager(applicationPath: str) -> str:
    projectPath = Path(applicationPath)

    if (projectPath / "uv.lock").exists():
        return "uv"
    if (projectPath / "poetry.lock").exists():
        return "poetry"
    if (projectPath / "Pipfile.lock").exists():
        return "pipenv"
    if (projectPath / "requirements.txt").exists():
        return "pip"
    if (projectPath / "pnpm-lock.yaml").exists():
        return "pnpm"
    if (projectPath / "yarn.lock").exists():
        return "yarn"
    if (projectPath / "bun.lockb").exists() or (
        projectPath / "bun.lock"
    ).exists():
        return "bun"
    if (projectPath / "package-lock.json").exists():
        return "npm"

    return "unknown"


def getScriptCommand(packageManager: str, scriptName: str) -> str:
    commands = {
        "npm": f"npm run {scriptName}",
        "pnpm": f"pnpm run {scriptName}",
        "yarn": f"yarn {scriptName}",
        "bun": f"bun run {scriptName}",
    }

    command = commands.get(packageManager)

    if not command:
        raise ValueError(
            f"Unsupported package manager: {packageManager}"
        )

    return command


def createDeploymentPlan(applications: dict) -> dict:
    services = []

    for applicationName, application in applications.items():
        frameworks = application.get("frameworks", [])
        scripts = application.get("scripts", {})
        runtimeInfo = application.get("runtime_info", {})
        applicationType = application.get("type", "Unknown")
        applicationPath = application.get("path", "")

        runtime = runtimeInfo.get("runtime", "unknown")
        packageManager = detectPackageManager(applicationPath)

        if runtime == "Python":
            applicationType = detectPythonApplicationType(
                applicationPath
            )

        buildCommand = None
        startCommand = None

        port = runtimeInfo.get("port")
        defaultPort = runtimeInfo.get("default_port")
        portStatus = runtimeInfo.get("status", "unknown")

        if "Vite" in frameworks:
            buildCommand = getScriptCommand(
                packageManager, "build"
            )
            startCommand = (
                f"{getScriptCommand(packageManager, 'preview')} "
                "--host 0.0.0.0 --port 4173 --strictPort"
            )
            port = 4173

        elif "Next.js" in frameworks:
            buildCommand = getScriptCommand(
                packageManager, "build"
            )
            startCommand = getScriptCommand(
                packageManager, "start"
            )
            port = port or defaultPort or 3000

        elif "Express" in frameworks or "Fastify" in frameworks:
            startCommand = scripts.get("start")
            port = port or defaultPort

        elif "FastAPI" in frameworks:
            startCommand = scripts.get(
                "start",
                "uvicorn main:app --host 0.0.0.0 --port 8000",
            )
            port = port or defaultPort or 8000

        elif "Flask" in frameworks:
            startCommand = scripts.get("start")
            port = port or defaultPort or 5000

        elif "Django" in frameworks:
            startCommand = scripts.get(
                "start",
                "python manage.py runserver 0.0.0.0:8000",
            )
            port = port or defaultPort or 8000

        databases = application.get("databases", [])
        databaseConnections = application.get("database_connections", [])
        # Environment variables are based on detected runtime metadata.
        environment = {}

        if (
            runtime == "Node.js"
            and applicationType == "Backend"
            and port
        ):
            environment["PORT"] = str(port)

        service = {
            "name": applicationName,
            "type": applicationType,
            "frameworks": frameworks,
            "runtime": runtime,
            "build_context": applicationPath,
            "build_command": buildCommand,
            "start_command": startCommand,
            "port": port,
            "default_port_candidate": defaultPort,
            "port_status": portStatus,
            "databases": databases,
            "database_connections": databaseConnections,
            "package_manager": packageManager,
            "environment": environment,
            "available_scripts": scripts,
        }

        services.append(service)

    deploymentPlan = {
        "services": services,
        "service_count": len(services),
        "databases": sorted({
            database
            for service in services
            for database in service["databases"]
        }),
    }

    return deploymentPlan
