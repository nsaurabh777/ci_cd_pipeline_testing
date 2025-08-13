## CI/CD Pipeline Tutorial (GitHub Actions + Python + Docker)

This is a tiny FastAPI project with a complete CI/CD pipeline using GitHub Actions. It shows:

- CI: Lint + tests on pull requests and pushes
- CD: Build and push a Docker image to GitHub Container Registry (GHCR) when merging to `main`

### What you'll learn

- How to structure a small Python service with tests
- How to configure GitHub Actions for CI (lint + test)
- How to build and publish Docker images to GHCR (CD)
- How to work with pull requests and main branch protections

---

### 1) Prerequisites

- GitHub account
- Git installed locally
- Python 3.12+ (local for running/tests, optional if you rely only on Actions)

---

### 2) Project structure

```
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── Dockerfile
├── README.md
├── requirements.txt
├── requirements-dev.txt
├── ruff.toml
├── pytest.ini
├── src/
│   └── app/
│       ├── __init__.py
│       └── main.py
└── tests/
    ├── conftest.py
    └── test_main.py
```

---

### 3) Run locally (optional)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements-dev.txt

# Lint
ruff check .

# Tests
pytest -q

# Run the app
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload --app-dir src
```

Open `http://localhost:8000/health` and you should see `{ "status": "ok" }`.

---

### 4) Create a GitHub repository and push

1. Create a new repository on GitHub (no template, empty). Note the `OWNER/REPO`.
2. Initialize and push from this directory:

```bash
git init
git add .
git commit -m "Initial commit: app + CI/CD"
git branch -M main
git remote add origin git@github.com:OWNER/REPO.git
git push -u origin main
```

Replace `OWNER/REPO` with your repo path.

---

### 5) How the pipeline works

- On pull requests to `main`:
  - Lints code with Ruff
  - Runs tests with Pytest

- On pushes to `main` (e.g., after merging a PR):
  - Repeats lint + tests
  - Builds a Docker image from `Dockerfile`
  - Publishes image to GHCR as `ghcr.io/OWNER/REPO:latest` and additional tags (branch/sha)

No extra secrets are needed for GHCR; the default `GITHUB_TOKEN` is used with `packages: write` permission.

---

### 6) Protect `main` (recommended)

In GitHub repo settings:

- Settings → Branches → Add rule for `main`
- Require PRs before merging, require status checks to pass (select the CI workflow), and optionally require approvals

---

### 7) Try the full cycle

1. Create a new feature branch:
   ```bash
   git checkout -b feature/demo
   ```
2. Make a small change (e.g., edit the response text), then commit and push:
   ```bash
   git add -A && git commit -m "Change hello message" && git push -u origin feature/demo
   ```
3. Open a Pull Request to `main`.
4. Observe the CI workflow running (lint + test). Fix any issues if needed.
5. Merge the PR. The `build-and-push-image` job will run and publish the Docker image to GHCR.

---

### 8) Pull and run the image from GHCR

The image name is `ghcr.io/OWNER/REPO:latest` once you've pushed to `main`.

```bash
docker login ghcr.io -u YOUR_GITHUB_USERNAME -p YOUR_GITHUB_PAT  # optional if you want to pull privately elsewhere
docker pull ghcr.io/OWNER/REPO:latest
docker run --rm -p 8000:8000 ghcr.io/OWNER/REPO:latest
```

Then visit `http://localhost:8000/health`.

Tip: You can also use branch and SHA tags that the workflow publishes.

---

### 9) Customize

- Add more tests in `tests/`
- Add lint rules in `ruff.toml`
- Add type checking (mypy) and security scans (bandit)
- Deploy the image to a cloud provider from GHCR (needs additional secrets)

---

### 10) Troubleshooting

- Workflow tab shows detailed logs for each step
- Ensure `main` branch exists and your Actions are enabled
- For GHCR visibility, check the repo "Packages" tab; set visibility as needed


