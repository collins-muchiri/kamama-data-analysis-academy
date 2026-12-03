# GitHub repository creation and deployment

The connected GitHub integration confirmed the authenticated account is `collins-muchiri`. It can work with existing accessible repositories, but its current action set does not include creating a new repository. Therefore this bundle is prepared locally; create the new remote repository once using the UI or `gh repo create`, then push this directory.

## Recommended repository identity
- Owner: `collins-muchiri`
- Name: `kamama-data-analysis-academy`
- Visibility: **Public**
- Description: `A free 24-week dual-track Python and R data analysis course from foundations to doctoral research practice.`
- Initialise with README: **No** (this bundle already contains README.md)
- Add .gitignore or licence through GitHub wizard: **No** (both already included)

## Option A — GitHub CLI (recommended)
1. Install Git and GitHub CLI.
2. From a terminal, run `gh auth login`.
3. Select `GitHub.com`, choose HTTPS or SSH, and complete the browser authentication flow.
4. Confirm with `gh auth status`.
5. From the parent directory of this folder, create the public repo and push the local contents:

```bash
cd kamama-data-analysis-academy
git init
git branch -M main
git add .
git commit -m "Initialise 24-week Python and R data analysis academy"
gh repo create collins-muchiri/kamama-data-analysis-academy --public --source=. --remote=origin --push
```

If `gh repo create` says the repository already exists, do not initialise a second remote or overwrite it; inspect the remote and reconcile the contents first.

## Option B — GitHub web UI, then push
1. Open https://github.com/new.
2. Select owner `collins-muchiri`.
3. Enter repository name `kamama-data-analysis-academy`.
4. Choose Public.
5. Leave “Add a README”, `.gitignore` and licence unchecked.
6. Click Create repository.
7. On your computer, open this folder in a terminal and run:

```bash
git init
git branch -M main
git add .
git commit -m "Initialise 24-week Python and R data analysis academy"
git remote add origin https://github.com/collins-muchiri/kamama-data-analysis-academy.git
git push -u origin main
```

Git may open a browser or credential manager. Do not paste tokens into commands or commit them.

## If HTTPS prompts for credentials
Prefer `gh auth login` or Git Credential Manager. A personal access token is a password-equivalent credential. Avoid broad, non-expiring tokens. If one is unavoidable, use a fine-grained token restricted to this repository with only the required permissions, store it in the credential manager and set an expiry.

## Branch and commit routine
```bash
git switch -c unit-01-analytical-charter
# edit files
git status
git diff
git add units/01-analytical-thinking-ethics-and-data-lifecycle
git commit -m "Add Unit 01 analytical charter project"
git push -u origin unit-01-analytical-charter
gh pr create --base main --head unit-01-analytical-charter --title "Add Unit 01 project" --body "Adds paired Python and R starter work."
```

Use small, descriptive commits. Protect `main` after the first successful push, and merge changes through pull requests.

## CI checks
- `course-ci` runs on pushes and pull requests to `main`.
- Python CI checks the 24-unit structure and runs pytest.
- R CI checks that all 24 unit directories include the required R/Python starter files.
- Fix failed checks before merging.

## GitHub Pages with Quarto
1. Push the bundle to `main`.
2. Open repository **Settings → Pages**.
3. Under **Build and deployment → Source**, choose **GitHub Actions**.
4. Open the **Actions** tab and confirm `publish-quarto-site` succeeds.
5. The course website should become available at `https://collins-muchiri.github.io/kamama-data-analysis-academy/`.
6. If the first deployment fails, inspect the Actions log; check Quarto rendering and Pages write permissions.

## Final deployment checklist
- [ ] New repository exists under the correct owner and is Public.
- [ ] Repository description and topics added (`python`, `r`, `data-analysis`, `statistics`, `sql`, `quarto`, `open-education`).
- [ ] Initial commit pushed to `main`.
- [ ] `.gitignore` verified; no `.env`, data dump or credential file staged.
- [ ] Python and R smoke tests pass locally.
- [ ] GitHub Actions CI passes.
- [ ] `main` protected; pull requests required for future changes.
- [ ] GitHub Pages source set to GitHub Actions.
- [ ] Quarto site deployed and links checked.
- [ ] README and unit navigation reviewed on GitHub mobile and desktop.
- [ ] Dataset licences and video links rechecked before each cohort.
