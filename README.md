# my-codes

Indexed Python code snippets packaged for `pip install` and automated PyPI publishing via GitHub Actions.

## Installation

Install from PyPI:

```bash
pip install my-codes01
```

Or install directly from GitHub:

```bash
pip install git+https://github.com/yashuus2817/my-codes.git
```

## Retrieving Codes in Python / Jupyter Notebook

### Live from GitHub (recommended in Jupyter / Colab)

```python
from mycodes import configure, get_code, list_codes

configure(username="yashuus2817", repository="my-codes")
list_codes()
code = get_code(1)
print(code)
```

You can also point `configure(...)` at any public GitHub repo that has `index.json` and `codes/` (pass `branch="main"` if needed, or `token="..."` for private repos).

### Offline / Bundled Mode

If you skip `configure(...)`, `mycodes` reads the `index.json` and `codes/` bundled inside the installed package:

```python
from mycodes import export_codes, get_code, list_codes

list_codes()
code = get_code(1)
print(code)

# Export all bundled files into a folder
export_codes("./retrieved_codes")
```

## CLI Usage

```bash
mycodes list
mycodes search addition
mycodes get 1
mycodes get 1 --out my_snippet.py
mycodes export --dir ./retrieved_codes

# Or fetch live from a GitHub repo via CLI
mycodes --user yashuus2817 --repo my-codes list
mycodes --user yashuus2817 --repo my-codes get 1
```

## Connecting GitHub & PyPI (Trusted Publishing)

1. Sign in at <https://pypi.org> → **Your Account → Publishing → Add a new pending publisher**:
   - **PyPI Project Name**: `my-codes01` (must match `name` in `pyproject.toml`)
   - **Owner**: `yashuus2817`
   - **Repository name**: `my-codes`
   - **Workflow name**: `publish.yml`
   - **Environment name**: `pypi`
2. In GitHub repo **Settings → Environments**, create an environment named `pypi`.
3. Bump `version` in `pyproject.toml` (and `src/mycodes/__init__.py`), push to `main`, and push a matching `v*` tag (e.g., `git tag v0.1.1 && git push origin v0.1.1`).
