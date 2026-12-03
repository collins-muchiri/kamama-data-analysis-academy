# Deployment and maintenance

This repository is already published at [GitHub](https://github.com/collins-muchiri/kamama-data-analysis-academy). The Quarto website is built from the files on `main` by GitHub Actions.

## One-time GitHub Pages setup

The deployment workflow builds successfully, but GitHub Pages must be enabled for the repository before the first deployment can be created.

1. Open [Repository Settings → Pages](https://github.com/collins-muchiri/kamama-data-analysis-academy/settings/pages).
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Save if GitHub presents a Save button.
4. Open the [Actions tab](https://github.com/collins-muchiri/kamama-data-analysis-academy/actions).
5. Select **publish-quarto-site** and choose **Run workflow** on branch `main`, or push a documentation change to trigger it.
6. Wait for the job to show a green success status. The deployed website should then be available at:
   https://collins-muchiri.github.io/kamama-data-analysis-academy/

The workflow includes `actions/configure-pages`, installs the Python/Jupyter dependencies, renders the Quarto project to `_site/`, uploads the Pages artifact and deploys it. If deployment still fails, inspect the failed step in Actions and confirm that Pages is enabled and the repository Actions permissions allow the workflow to create deployments.

## Local development setup

1. Install Git, GitHub CLI, Python 3.11+ and R.
2. Authenticate without exposing credentials:

```powershell
gh auth login
gh auth status
```

3. Clone the existing repository:

```powershell
cd $HOME\Downloads
git clone https://github.com/collins-muchiri/kamama-data-analysis-academy.git
cd .\kamama-data-analysis-academy
```

4. Create and activate a virtual environment, then install dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Install R packages as described in [SETUP.md](SETUP.md). Install Quarto from its official installer.
6. Run tests and render the site:

```powershell
python -m pytest
quarto render
```

7. Review changes before committing:

```powershell
git status
git diff
git add .
git commit -m "Describe the course update"
git push
```

## Branch and contribution routine

Use a focused branch for substantial changes:

```powershell
git switch -c unit-01-analytical-charter
# edit the unit files
git status
git diff
git add units/01-analytical-thinking-ethics-and-data-lifecycle
git commit -m "Improve Unit 01 analytical charter"
git push -u origin unit-01-analytical-charter
gh pr create --base main --head unit-01-analytical-charter --title "Improve Unit 01" --body "Updates the project brief and paired Python/R work."
```

Keep secrets, private participant records and restricted datasets out of commits. Use Git Credential Manager or `gh auth login`; never paste a personal access token into a command, notebook, workflow or source file.

## Continuous integration

- `course-ci` validates the expected 24-unit structure and runs Python tests.
- The publishing workflow renders Quarto and deploys the generated site.
- Review the Actions tab after each change to the curriculum, notebooks, requirements or website configuration.

## Final operational checklist

- [x] Public repository exists under the intended owner.
- [x] Course files and roadmap alignment are committed to `main`.
- [x] Python course CI passes.
- [x] Quarto renders successfully in GitHub Actions.
- [ ] GitHub Pages source is set to **GitHub Actions**.
- [ ] Publishing workflow completes successfully and the live website is checked.
- [ ] Repository description and topics are reviewed.
- [ ] Main-branch protection is enabled if desired.
- [ ] Dataset licences, attribution and video links are rechecked before each cohort.
