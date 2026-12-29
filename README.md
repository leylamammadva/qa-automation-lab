# QA Automation Lab

A self-contained web-testing portfolio project with a local demo store and a
reusable pytest/Playwright suite. Tests run against the included application;
no public test target or external credentials are needed.

## What is included

- FastAPI demo storefront with health, catalog, and order endpoints.
- API contract and input-validation coverage using `TestClient`.
- Browser checkout coverage with Playwright.
- Reusable fixtures and stable, user-facing selectors.
- A CI workflow that starts the app and runs API and Chromium tests.

## Quick start

Requires Python 3.11 or newer.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
uvicorn app.main:app --reload
```

In another terminal:

```powershell
pytest
```

The storefront runs at `http://127.0.0.1:8000`. API tests use an in-process
test client; browser tests start an isolated local server automatically.

## Project structure

```text
app/              local FastAPI application and static storefront
tests/api/        API contract and validation tests
tests/ui/         Playwright end-to-end tests
.github/workflows/ CI configuration
```

## Safety

The suite targets only the bundled local demo application. It contains no
credentials and does not probe third-party systems.

## License

MIT
