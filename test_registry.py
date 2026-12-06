from pathlib import Path
import subprocess
import tempfile

import mlflow

from import_giky_skills import SOURCE, import_drafts


org = "giky-api"
first = import_drafts(org)
second = import_drafts(org)
versions = {(entry.name, entry.version, entry.status) for entry in first}
assert len(versions) == 20 and all(ver == 1 and status == "draft" for _, ver, status in versions)
assert versions == {(entry.name, entry.version, entry.status) for entry in second}
discovered = mlflow.genai.search_skills(filter_string=f"organization = '{org}'")
assert {entry.name for entry in discovered} == {name for name, _, _ in versions}

with tempfile.TemporaryDirectory() as target_dir:
    repo_path = Path(target_dir) / "reference"
    subprocess.run(["git", "clone", "--quiet", SOURCE.url, str(repo_path)], check=True)
    subprocess.run(["git", "-C", str(repo_path), "checkout", "--quiet", SOURCE.ref], check=True)
    source_root = repo_path / SOURCE.subpath
    for item in first:
        downloaded = mlflow.genai.pull(f"skills:/@{org}/{item.name}/{item.version}",
                                       destination=Path(target_dir) / item.name)
        assert (Path(downloaded) / "SKILL.md").read_bytes() == (source_root / item.name / "SKILL.md").read_bytes()

print("MLflow verified 20 draft imports, repeat reuse, search discovery, and exact pulled Skill contents.")
