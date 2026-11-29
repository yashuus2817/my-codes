# my-codes

Indexed Python code snippets packaged for `pip install` and automated PyPI publishing via GitHub Actions.

## Installation

Install from PyPI (once published):

```bash
pip install my-codes-yashuus2817
```

Or install directly from GitHub:

```bash
pip install git+https://github.com/yashuus2817/my-codes.git
```

## Retrieving Codes After `pip install`

### CLI Usage

```bash
# List all indexed snippets
my-codes list

# Filter by category or tag
my-codes list --category "Basic Python"
my-codes list --tag basics

# Search snippets by keyword
my-codes search addition

# Print snippet #1 to stdout
my-codes get 1

# Save snippet #1 to a file
my-codes get 1 --out my_snippet.py

# Export all available snippets + index.json into a folder
my-codes export --dir ./retrieved_codes

# Show where the bundled codes live on disk
my-codes path
```

### Python API

```python
import my_codes

# List entries from index.json
entries = my_codes.list_codes()

# Read source code for entry "1"
source = my_codes.get_code("1")
print(source)

# Export all bundled files to a directory
result = my_codes.export_codes("./retrieved_codes")
print(result["exported"])
```

## Connecting GitHub & PyPI (Trusted Publishing)

This repository includes `.github/workflows/publish.yml` configured for **PyPI Trusted Publishing (OIDC)**—no API tokens or passwords need to be stored in GitHub Secrets.

1. **Create / sign in to your PyPI account** at <https://pypi.org>.
2. **Add a Pending Publisher on PyPI**:
   - Go to **Your Account → Publishing → Add a new pending publisher** (or **Manage → Publishing** if the project already exists).
   - **PyPI Project Name**: `my-codes-yashuus2817` (must match `name` in `pyproject.toml`).
   - **Owner**: `yashuus2817`
   - **Repository name**: `my-codes`
   - **Workflow name**: `publish.yml`
   - **Environment name**: `pypi`
3. **Create the `pypi` Environment in GitHub** (recommended):
   - In GitHub repo **Settings → Environments**, create an environment named `pypi`.
4. **Push these changes and publish**:
   - Commit and push to `main`.
   - Create and push a version tag (matching `version` in `pyproject.toml`), e.g.:
     ```bash
     git tag v0.1.0
     git push origin v0.1.0
     ```
   - Or publish a GitHub Release, or run the **Publish to PyPI** workflow manually from the **Actions** tab.
5. Whenever you add new files under `codes/` and update `index.json`, bump `version` in `pyproject.toml`, push, and tag a new release—GitHub Actions will automatically build and publish to PyPI.
