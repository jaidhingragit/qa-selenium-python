# 07 — QA Selenium Python

[![Selenium Tests](https://github.com/YOUR_USERNAME/qa-portfolio/actions/workflows/selenium-tests.yml/badge.svg)](https://github.com/YOUR_USERNAME/qa-portfolio/actions/workflows/selenium-tests.yml)

## Why Selenium?

Selenium remains the industry standard for cross-browser, end-to-end UI testing — it drives a real browser exactly as a user would, catching rendering bugs, focus management issues, and JavaScript-heavy interactions that unit and API tests miss entirely. Paired with Python's pytest ecosystem, it gives QA engineers readable tests, rich HTML reports, and seamless integration into any CI pipeline.

## Tech Stack

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Selenium](https://img.shields.io/badge/Selenium-4.x-green?logo=selenium)
![pytest](https://img.shields.io/badge/pytest-7.x-orange?logo=pytest)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub_Actions-black?logo=githubactions)
![WebDriver Manager](https://img.shields.io/badge/webdriver--manager-auto-lightgrey)

## Install & Run Locally

```bash
# 1. Clone the repo and navigate to this project
cd qa-portfolio/07-qa-selenium-python

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run all tests (Chrome, headed by default)
pytest tests/ -v
```

> Chrome and Firefox are managed automatically by `webdriver-manager` — no manual driver downloads needed.

## Run a Specific Test File

```bash
pytest tests/test_login.py -v
pytest tests/test_alerts.py -v
```

## Run in Headless Mode

```bash
# Via environment variable
HEADLESS=true pytest tests/ -v

# Or via CLI flag
pytest tests/ --headless -v
```

## Generate an HTML Report

```bash
pytest tests/ --html=docs/reports/report.html --self-contained-html -v
```

## Test Coverage

| Page                     | Test File              | Scenarios                                          | Count |
|--------------------------|------------------------|----------------------------------------------------|-------|
| `/login`                 | test_login.py          | Valid login, invalid username/password, empty, logout | 5  |
| `/dropdown`              | test_dropdown.py       | Default option, select Option 1, select Option 2   | 3     |
| `/checkboxes`            | test_checkboxes.py     | Initial states, check, uncheck, both checked       | 5     |
| `/javascript_alerts`     | test_alerts.py         | Accept alert/confirm, dismiss confirm, prompt text | 5     |
| `/windows`               | test_windows.py        | New window opens, text, switch back, title intact  | 4     |
| `/drag_and_drop`         | test_drag_drop.py      | Drag A→B, columns swap                             | 2     |
| **Total**                |                        |                                                    | **22** |

## Page Object Diagram

```
BasePage
  ├── LoginPage       (/login)
  ├── DropdownPage    (/dropdown)
  ├── CheckboxesPage  (/checkboxes)
  ├── AlertsPage      (/javascript_alerts)
  ├── WindowsPage     (/windows)
  └── DragDropPage    (/drag_and_drop)
```

Each Page Object encapsulates locators and interactions for a single page, keeping test files free of raw selectors.

## Folder Structure

```
07-qa-selenium-python/
├── .github/
│   └── workflows/
│       └── selenium-tests.yml   # CI pipeline
├── docs/
│   ├── reports/
│   │   └── sample-report.md     # Sample HTML report summary
│   └── screenshots/             # Auto-saved on test failure
├── fixtures/
│   └── test_data.py             # Shared test data constants
├── pages/
│   ├── base_page.py             # Shared Selenium helpers
│   ├── login_page.py
│   ├── dropdown_page.py
│   ├── checkboxes_page.py
│   ├── alerts_page.py
│   ├── windows_page.py
│   └── drag_drop_page.py
├── tests/
│   ├── test_login.py
│   ├── test_dropdown.py
│   ├── test_checkboxes.py
│   ├── test_alerts.py
│   ├── test_windows.py
│   └── test_drag_drop.py
├── conftest.py                  # WebDriver fixture + screenshot hook
├── requirements.txt
└── README.md
```
