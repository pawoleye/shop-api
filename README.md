# Shop API with AI quality and security pipeline

A small Flask API used to demonstrate a GitHub Actions pipeline: SAST, SCA,
secret and IaC scanning, AI-written unit tests, and AI-proposed draft PRs.

**Warning:** this code contains deliberate bugs and a SQL injection. Do not deploy it.

## Run locally
    pip install -r requirements.txt
    python -m pytest
    python -m src.app

## Pipeline setup
- Secret: `ANTHROPIC_API_KEY`
- Variables: `SETUP_COMMAND` = `pip install -r requirements.txt`,
  `TEST_COMMAND` = `python -m pytest`
- Settings > Actions > General: allow Actions to create pull requests
