# Harvee Technologies – QA Automation Assessment

A traceable manual and UI automation solution for the Sauce Demo shop-and-checkout use case.

## Stack

- Python 3.12+
- Playwright (Python, synchronous API)
- pytest
- pytest-html
- python-dotenv

## Repository layout

```text
harvee-qa-automation-assessment/
├── answers/
│   └── ANSWERS.md
├── tests/
│   ├── pages/
│   │   ├── __init__.py
│   │   ├── base_page.py
│   │   ├── login_page.py
│   │   ├── inventory_page.py
│   │   ├── cart_page.py
│   │   └── checkout_pages.py
│   ├── test_login.py
│   ├── test_inventory_cart.py
│   ├── test_checkout.py
│   └── test_security.py
├── .env.example
├── .gitignore
├── AI_USAGE.md
├── conftest.py
├── config.py
├── pytest.ini
└── requirements.txt
```

## Setup

Prerequisites: Python 3.12 or newer and an internet connection to access the public Sauce Demo practice site.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium
Copy-Item .env.example .env
```

### macOS / Linux

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium
cp .env.example .env
```

Review `.env` if you need to change the base URL or test credentials. The default public practice-site values are supplied in `.env.example`. Do not commit `.env`.

## Run

Run the full suite:

```bash
pytest
```

To run with a visible browser, set `HEADLESS=false` in `.env`, then run `pytest`.

Run a single traceable case:

```bash
pytest -k TC05
```

Run a test file:

```bash
pytest tests/test_checkout.py
```

The suite writes `reports/report.html` and JUnit XML to `reports/junit.xml`. A screenshot is saved under `artifacts/screenshots/` for each failed test. The browser is isolated per test, so tests can run independently and in any order.

## Manual-to-automated traceability

| Manual ID | Automated test | Coverage |
|---|---|---|
| TC01 | `test_TC01_standard_user_can_log_in` | Standard login |
| TC02 | `test_TC02_locked_out_user_sees_error` | Locked-out login |
| TC03 | Manual only | Blank login fields; optional extension |
| TC04 | Manual only | Invalid credentials; optional extension |
| TC05 | `test_TC05_sort_price_low_to_high_orders_entire_list` | Entire price list sorted ascending |
| TC06 | `test_TC06_sort_price_high_to_low_orders_entire_list` | Entire price list sorted descending |
| TC07 | Manual only | Name A–Z and Z–A |
| TC08 | `test_TC08_add_two_items_remove_one_and_verify_cart` | Badge and cart contents |
| TC09 | Manual only | Remove item from products page |
| TC10 | Manual only | Empty cart state |
| TC11 | `test_TC11_checkout_computes_total_and_finishes_order` | Subtotal + tax = total; order confirmation; cart empty |
| TC12 | Manual only | Cancel checkout |
| TC13 | `test_TC13_checkout_required_fields_validation` | Parameterized missing first/last/postal field errors |
| TC14 | Manual only | Boundary/long checkout values |
| TC15 | Manual only | Checkout navigation/back behavior |
| TC16 | Manual only | Cart persists during checkout navigation |
| TC17 | Manual only | Keyboard-only usability |
| TC18 | Manual only | Responsive viewport |
| TC19 | Manual only | Accessibility/name/label review |
| TC20 | `test_TC20_logged_out_user_cannot_open_inventory_by_url` | Direct URL after logout |
| TC21 | Manual only | Browser refresh/back after logout |
| TC22 | Manual only | 15-minute exploratory charter |

> The suite automates eight distinct manual case IDs: TC01, TC02, TC05, TC06, TC08, TC11, TC13 and TC20. TC13 is parameterized into three executions, so the suite runs nine test cases across seven pytest test functions.

## How this grows to 200 tests

Keep page objects focused on reusable page behavior and keep business assertions in test modules. Organize tests by feature and tag them as smoke, regression, negative, accessibility, and cross-browser. Move users, products, and checkout datasets into fixtures or JSON files; use parameterization for equivalent input variations without duplicating code. Add API tests for service-level rules and contract checks where client APIs exist, plus unit tests for calculation logic. Add Chromium, Firefox, and WebKit CI jobs, parallel execution with pytest-xdist, stable test data setup/cleanup, and a quarantining policy for confirmed flaky tests. At 200 tests, enforce code review, naming conventions, ownership, execution-time budgets, and trend reporting so the suite remains maintainable rather than simply larger.

## Assumptions / scope

- Only `https://www.saucedemo.com/` is used, as required.
- The known public practice credentials are configurable through environment variables.
- A non-empty postal code is accepted by the practice application; format validation is not assumed unless product requirements say otherwise.
- Tax is read from the checkout overview and the expected total is calculated from the displayed subtotal and tax, avoiding hard-coded tax rates.
- This is a UI-level demonstration. No private client API or backend access is assumed.
