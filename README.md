# QA Automation Lab

A self-contained web-testing portfolio project with a small local demo store
and a reusable pytest/Playwright suite. Tests run only against the included
application, so the checks do not depend on a public practice site.

## What it will demonstrate

- API checks for health, product listing, order creation, and invalid input.
- Browser checks for the customer purchase flow and visible validation.
- Reusable fixtures, selectors, configuration, and readable failure output.
- A CI workflow that starts the demo app and runs the same test suite.

## Planned layout

```text
app/              local demo application and static storefront
tests/api/        API contract and validation tests
tests/ui/         Playwright end-to-end tests
```

## Development

Requires Python 3.11 or newer.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
pytest
```

The demo service and exact commands will be documented with the first
implementation release.

## Safety

The suite targets only the bundled local demo application. It contains no
credentials and does not probe third-party systems.

## License

MIT
