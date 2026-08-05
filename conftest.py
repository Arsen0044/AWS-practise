import allure
import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright, Page


@pytest.fixture(scope="session", autouse=True)
def global_setup():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://www.saucedemo.com/")
        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        page.wait_for_url("**/inventory.html")

        context.storage_state(path="auth_state.json")
        browser.close()


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "no_viewport": True,
        "ignore_https_errors": True,
        "storage_state": "auth_state.json",
    }

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": True,
        "args": ["--start-maximized"],
    }

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    page: Page | None = item.funcargs.get("page")

    if page is None:
        return

    if report.failed:

        # ---------------- Screenshot ----------------

        try:
            allure.attach(
                page.screenshot(full_page=True),
                name="Screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception:
            pass

        # ---------------- Video ----------------

        try:
            if page.video:
                video_path = page.video.path()

                if Path(video_path).exists():
                    allure.attach.file(
                        video_path,
                        name="Video",
                        attachment_type=allure.attachment_type.WEBM,
                    )
        except Exception:
            pass

        # # ---------------- Trace ----------------
        #
        # trace = Path("trace.zip")
        #
        # if trace.exists():
        #     allure.attach.file(
        #         trace,
        #         name="Trace",
        #         attachment_type=allure.attachment_type.ZIP,
        #     )



