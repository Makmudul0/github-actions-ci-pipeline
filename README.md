# GitHub Actions CI Pipeline

A small Python app with a proper CI setup on GitHub Actions. Every push runs the tests on three Python versions and then builds the Docker image and checks that the app answers on its health endpoint.

I made this to practise the parts of CI that matter in real projects. Matrix builds, caching, saved test reports and a Docker build that only runs after the tests pass.

## How it works

The workflow lives in `.github/workflows/ci.yml` and has two jobs.

The test job runs on Python 3.10, 3.11 and 3.12. It uses the pip cache from setup python so installs stay fast and it saves the test output as an artifact for 7 days. If one version fails the others still run, so I can see exactly which version broke.

The docker job waits for the test job. It builds the image, starts a container and calls `/health` until the app answers. If the app never comes up the job prints the container logs and fails.

Old runs on the same branch are cancelled when a new push comes in. The workflow token only has read access to the code.

## The app

`app.py` is a tiny server using only the standard library.

- `GET /health` returns the status and version
- `GET /version` returns the version
- `GET /add?a=2&b=3.5` adds two numbers

## Run it locally

```
python3 app.py
curl http://127.0.0.1:8000/health
```

Run the tests:

```
python3 -m unittest discover -s tests -v
```

Check the workflow file before pushing. This needs pyyaml:

```
pip install pyyaml
python3 scripts/check_workflow.py
```

Build with Docker:

```
docker build -t ci-demo .
docker run -p 8000:8000 ci-demo
```

## What I learned

The word `on` in yaml can be read as the boolean true by older yaml parsers. My checker script handles both keys because of that.

A green test job is not enough on its own. The docker job starting the real container caught problems for me in other projects that unit tests never saw, so I kept that step in.

Saving the test report as an artifact sounds small but it helps a lot when a run fails on a version I do not have on my own machine.
