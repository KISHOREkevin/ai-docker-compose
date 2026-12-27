
from .projectscanner import projectScanner
from .projectanalyser import projectAnalyser
from .deploymentPlanner import createDeploymentPlan
from .dockerfileGenerator import (
    generateDockerfile,
    validateService,
    generateDockerignore,
)
from .dockerComposeGenerator import generateDockerCompose

from pathlib import Path
import sys


def main() -> None:
    scannedFiles = projectScanner(sys.argv)
    analysisResult = projectAnalyser(scannedFiles)

    deploymentPlan = createDeploymentPlan(
        analysisResult.get("applications", {})
    )

    for service in deploymentPlan["services"]:
        print(f"\n--- {service['name']} ---")

        issues = validateService(service)

        if issues:
            print("Validation issues:")
            for issue in issues:
                print(f"- {issue}")
            continue

        dockerfile = generateDockerfile(service)

        dockerfilePath = (
            Path(service["build_context"]) / "Dockerfile.generated"
        )

        if dockerfilePath.exists():
            print(f"File already exists, skipping: {dockerfilePath}")
        else:
            dockerfilePath.write_text(
                dockerfile,
                encoding="utf-8",
            )
            print(f"Dockerfile saved to: {dockerfilePath}")

        dockerignorePath = (
            Path(service["build_context"]) / ".dockerignore"
        )

        if not dockerignorePath.exists():
            dockerignorePath.write_text(
                generateDockerignore(),
                encoding="utf-8",
            )
            print(f"Dockerignore saved to: {dockerignorePath}")

    # Generate Docker Compose after processing all services.
    if deploymentPlan["services"]:
        composeOutputPath = (
            Path(deploymentPlan["services"][0]["build_context"])
            .resolve()
            .parent
            / "docker-compose.yml"
        )

        generateDockerCompose(
            deploymentPlan,
            str(composeOutputPath),
        )


if __name__ == "__main__":
    main()
