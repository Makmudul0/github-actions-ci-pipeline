"""Small local check for the workflow file before pushing.

GitHub will only tell us about a broken workflow after a push, so this
catches the common mistakes early. Needs pyyaml.
"""

import sys

try:
    import yaml
except ImportError:
    print("pyyaml is not installed, run: pip install pyyaml")
    sys.exit(2)

problems = []

with open(".github/workflows/ci.yml") as f:
    data = yaml.safe_load(f)

# yaml 1.1 reads the word on as True, so check both keys
triggers = data.get("on") or data.get(True)
if not triggers:
    problems.append("no triggers found")

jobs = data.get("jobs") or {}
for name in ("test", "docker"):
    if name not in jobs:
        problems.append(f"job {name} is missing")

test_job = jobs.get("test", {})
versions = (
    test_job.get("strategy", {}).get("matrix", {}).get("python-version", [])
)
if len(versions) < 2:
    problems.append("test matrix should cover more than one python version")

docker_job = jobs.get("docker", {})
needs = docker_job.get("needs")
if needs != "test" and needs != ["test"]:
    problems.append("docker job should wait for the test job")

for job_name, job in jobs.items():
    for step in job.get("steps", []):
        uses = step.get("uses", "")
        if uses and "@" not in uses:
            problems.append(f"{job_name} step {uses} has no version pinned")

if problems:
    for problem in problems:
        print("problem:", problem)
    sys.exit(1)

print(f"workflow looks ok, {len(jobs)} jobs and {len(versions)} python versions")
