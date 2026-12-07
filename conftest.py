from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright
from config import HEADLESS

ARTIFACTS = Path("artifacts/screenshots")
REPORTS = Path("reports")


def pytest_configure(config):
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)


@pytest.fixture
def page():
    # A new browser context per test gives each test isolated cookies and cart state.
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=HEADLESS)
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()
        yield page
        context.close()
        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page is not None:
            safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in item.nodeid)
            path = ARTIFACTS / f"{safe_name}.png"
            try:
                page.screenshot(path=str(path), full_page=True)
                # Attach screenshot path to pytest-html when the plugin is active.
                extras = getattr(report, "extras", [])
                try:
                    from pytest_html import extras as html_extras
                    extras.append(html_extras.image(str(path), name="Failure screenshot"))
                    report.extras = extras
                except Exception:
                    pass
            except Exception as exc:
                print(f"Could not capture failure screenshot: {exc}")
