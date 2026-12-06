"""Import the pinned Giky visual workflows into an authorized MLflow registry."""

import argparse
import json

import mlflow
from mlflow.genai import GitSource


SOURCE = GitSource(
    url="https://github.com/shisan12323/giky-api-claude-code.git",
    ref="8419dcf1336910981ebe48cf447391efb2602ac6",
    subpath="plugins/giky-api/skills",
)


def import_drafts(organization):
    return mlflow.genai.import_skills(source=SOURCE, organization=organization, status="draft")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tracking-uri", required=True, help="An MLflow server where you can add Skill drafts")
    parser.add_argument("--organization", default="giky-api", help="Namespace for the imported Skill versions")
    args = parser.parse_args()
    mlflow.set_tracking_uri(args.tracking_uri)
    versions = import_drafts(args.organization)
    print(json.dumps([{
        "name": version.name, "version": version.version, "status": version.status,
    } for version in versions], indent=2))


if __name__ == "__main__":
    main()
