# Commands

Every command you need to set up and run the notebooks. Commands are for Git Bash or PowerShell on Windows. Where they differ, both are shown.

This repo's setup:

| Setting | Value |
|---|---|
| Account | `agenticdivesh@gmail.com` |
| Default project | `tactile-ripsaw-518020-c6` ("google course") |
| Billing account | `019B46-2C5ED2-B43964` |
| Region / location | `global` |

---

## 1. gcloud login and accounts

```bash
gcloud auth login                                   # log gcloud in (opens a browser)
gcloud auth application-default login               # log in Python libraries (needed by the notebooks)
gcloud auth list                                    # see logged-in accounts (* = active)
gcloud config set account agenticdivesh@gmail.com   # switch the active account
gcloud auth revoke OTHER_ACCOUNT@gmail.com          # log an account out
```

## 2. Projects

```bash
gcloud projects list                                        # list your projects
gcloud config set project tactile-ripsaw-518020-c6          # set the default project
gcloud config get-value project                             # show the default project
gcloud auth application-default set-quota-project tactile-ripsaw-518020-c6   # bill Python calls to this project

# Create a new project (the ID must be unique worldwide)
gcloud projects create my-new-project-id --name="My New Project"

# Delete a project (it is shut down, then removed after 30 days)
gcloud projects delete my-old-project-id

# Bring back a deleted project within 30 days
gcloud projects undelete my-old-project-id
```

## 3. Billing (where your credits are)

```bash
gcloud billing accounts list                                         # list billing accounts
gcloud billing projects describe tactile-ripsaw-518020-c6            # is billing on for this project?
gcloud billing projects link my-new-project-id --billing-account=019B46-2C5ED2-B43964   # turn billing on for a new project
gcloud billing projects unlink my-old-project-id                     # turn billing off
```

To check how much credit is left, open the console: **Billing → Credits** (https://console.cloud.google.com/billing).

## 4. Enable APIs

```bash
# Required for the notebooks
gcloud services enable aiplatform.googleapis.com            # Vertex AI (all models)
gcloud services enable cloudresourcemanager.googleapis.com  # needed by gcloud for project checks

# See and manage enabled APIs
gcloud services list --enabled
gcloud services disable aiplatform.googleapis.com           # turn an API off
```

## 5. Python environment (uv)

```bash
uv venv .venv                                       # create the virtual environment
uv pip install --python .venv -r requirements.txt   # install everything
uv pip list --python .venv                          # see what is installed

# Activate it
source .venv/Scripts/activate        # Git Bash
.venv\Scripts\Activate.ps1           # PowerShell
```

## 6. Configure .env

```bash
cp .env.example .env      # then edit GOOGLE_CLOUD_PROJECT if you use another project
```

`.env` is in `.gitignore`, so it is never committed.

## 7. Run the notebooks

```bash
.venv/Scripts/python scripts/check_models.py         # check you can reach all 6 models
.venv/Scripts/python scripts/run_notebooks.py        # run all notebooks, save outputs in place
.venv/Scripts/python scripts/run_notebooks.py 1 5    # run only notebooks 1 and 5
```

Or open a notebook in VS Code, pick the `.venv` kernel, and click **Run All**.

## 8. Git

```bash
git pull                     # get the latest changes
git status                   # see what you changed
git add -A && git commit -m "Your message"
git push                     # needs write access to the GitHub repo
```

## 9. Clean up (stop spending credits)

```bash
gcloud services disable aiplatform.googleapis.com --project tactile-ripsaw-518020-c6
gcloud projects delete tactile-ripsaw-518020-c6     # removes everything in the project
```
