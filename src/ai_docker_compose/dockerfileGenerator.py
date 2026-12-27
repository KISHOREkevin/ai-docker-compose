
import json
import shlex


from pathlib import Path



def dockerCommand(command: str) -> str:
    """Convert a command into Docker's JSON exec format."""
    parts = shlex.split(command)

    if not parts:
        raise ValueError("Command cannot be empty")

    return json.dumps(parts)


def generateNodeDockerfile(service: dict) -> str:
    """Generate a Dockerfile for a Node.js application."""
    packageManager = service.get("package_manager", "npm")
    buildCommand = service.get("build_command")
    startCommand = service.get("start_command")
    frameworks = service.get("frameworks", [])
    port = service.get("port")

    if not startCommand:
        raise ValueError(
            f"No start command found for {service.get('name')}"
        )

    if packageManager not in {"npm", "pnpm", "yarn", "bun"}:
        raise ValueError(
            f"Unsupported Node.js package manager: {packageManager}"
        )

    lines = [
        "FROM node:22-alpine",
        "",
        "WORKDIR /app",
        "",
    ]

    # Copy the manifest and the relevant lockfile first.
    lines.append("COPY package.json ./")

    lockfiles = {
        "npm": "package-lock.json",
        "pnpm": "pnpm-lock.yaml",
        "yarn": "yarn.lock",
        "bun": "bun.lock",
    }

    lockfile = lockfiles[packageManager]
    lines.append(f"COPY {lockfile} ./")

    if packageManager == "pnpm":
        applicationPath = Path(service["build_context"])

        if (applicationPath / "pnpm-workspace.yaml").is_file():
            lines.append("COPY pnpm-workspace.yaml ./")
        lines.extend([
            "",
            "RUN corepack enable",
            "RUN pnpm install --frozen-lockfile",
        ])
    elif packageManager == "npm":
        lines.extend([
            "",
            "RUN npm ci",
        ])
    elif packageManager == "yarn":
        lines.extend([
            "",
            "RUN corepack enable",
            "RUN yarn install --immutable",
        ])
    elif packageManager == "bun":
        lines.extend([
            "",
            "RUN npm install -g bun",
            "RUN bun install --frozen-lockfile",
        ])

    lines.extend([
        "",
        "COPY . .",
        "",
    ])

    if buildCommand:
        lines.append(f"RUN {buildCommand}")
        lines.append("")

    if port:
        lines.append(f"EXPOSE {int(port)}")
        lines.append("")

    lines.extend([
        f"CMD {dockerCommand(startCommand)}",
        "",
    ])

    return "\n".join(lines)


def generatePythonDockerfile(service: dict) -> str:
    """Generate a Dockerfile for a Python application."""
    packageManager = service.get("package_manager", "pip")
    startCommand = service.get("start_command")
    port = service.get("port")

    if packageManager not in {"uv", "pip"}:
        raise ValueError(
            f"Unsupported Python package manager: {packageManager}"
        )

    if not startCommand:
        availableScripts = service.get("available_scripts", {})

        if availableScripts:
            scriptName = next(iter(availableScripts))
            startCommand = f"uv run {scriptName}"
        else:
            raise ValueError(
                f"No start command found for {service.get('name')}"
            )

    lines = [
        "FROM python:3.12-slim",
        "",
        "WORKDIR /app",
        "",
    ]

    if packageManager == "uv":
        lines.extend([
            "COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/",
            "COPY pyproject.toml ./",
            "",
            "# Copy the lockfile when the project has one.",
            "# The generator should verify its existence.",
            "COPY uv.lock ./",
            "",
        ])

        # Copy the application before syncing so that local project
        # packages and CLI entry points can be installed correctly.
        lines.extend([
            "COPY . .",
            "",
            "RUN uv sync --frozen --no-dev",
            "",
        ])
    else:
        lines.extend([
            "COPY requirements.txt ./",
            "RUN pip install --no-cache-dir -r requirements.txt",
            "",
            "COPY . .",
            "",
        ])

    if port:
        lines.extend([
            f"EXPOSE {int(port)}",
            "",
        ])

    lines.extend([
        f"CMD {dockerCommand(startCommand)}",
        "",
    ])

    return "\n".join(lines)


def validateNodeFiles(applicationPath: Path, packageManager: str) -> list[str]:
    issues = []

    if not (applicationPath / "package.json").is_file():
        issues.append("Missing required file: package.json")

    lockfiles = {
        "npm": ["package-lock.json"],
        "pnpm": ["pnpm-lock.yaml"],
        "yarn": ["yarn.lock"],
        "bun": ["bun.lock", "bun.lockb"],
    }

    if packageManager not in lockfiles:
        issues.append(f"Unsupported package manager: {packageManager}")
    else:
        expectedLockfiles = lockfiles[packageManager]

        if not any(
            (applicationPath / filename).is_file()
            for filename in expectedLockfiles
        ):
            issues.append(
                f"Missing lockfile for {packageManager}: "
                f"{', '.join(expectedLockfiles)}"
            )

    return issues


def validateService(service: dict) -> list[str]:
    issues = []

    applicationPath = Path(service.get("build_context", ""))

    if not applicationPath.is_dir():
        return [f"Build context does not exist: {applicationPath}"]

    runtime = service.get("runtime")
    packageManager = service.get("package_manager")

    if runtime == "Node.js":
        issues.extend(
            validateNodeFiles(applicationPath, packageManager)
        )

    elif runtime == "Python":
        if packageManager == "uv":
            for filename in ("pyproject.toml", "uv.lock"):
                if not (applicationPath / filename).is_file():
                    issues.append(f"Missing required file: {filename}")

        elif packageManager == "pip":
            if not (applicationPath / "requirements.txt").is_file():
                issues.append("Missing required file: requirements.txt")

        else:
            issues.append(
                f"Unsupported Python package manager: {packageManager}"
            )

    else:
        issues.append(f"Unsupported runtime: {runtime}")

    if not service.get("start_command"):
        issues.append("No start command was detected.")

    return issues



from pathlib import Path


def generateDockerignore() -> str:
    return """node_modules/
.next/
.nuxt/
.output/
dist/
build/
coverage/
.git/
.venv/
venv/
__pycache__/
*.py[cod]
.env
.env.*
!.env.example
Dockerfile.generated
"""


def generateDockerfile(service: dict) -> str:
    """Choose a Dockerfile template based on the detected runtime."""
    runtime = service.get("runtime")
    applicationType = service.get("type")

    if applicationType == "CLI":
        if runtime == "Python":
            return generatePythonDockerfile(service)

    if runtime == "Node.js":
        return generateNodeDockerfile(service)

    if runtime == "Python":
        return generatePythonDockerfile(service)

    raise ValueError(
        f"Unsupported runtime or application type: "
        f"{runtime} / {applicationType}"
    )
