import pytest
from playwright.sync_api import Playwright, sync_playwright
from pytest import mark


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False, devtools=True)
    context = browser.new_context()
    page = context.new_page()

    page.goto("http://127.0.0.1:8000")
    page.get_by_role("textbox", name="username").fill("alice")
    page.get_by_label("Password:").fill("Qamania123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("link", name="Create new test").click()
    page.locator("#id_name").click()
    page.locator("#id_name").fill("hello")
    page.get_by_label("Test description").fill("world")
    page.get_by_role("button", name="Create").click()
    page.get_by_role("link", name="Test Cases").click()

    assert page.query_selector("(//tr[@class='testRow_12']/following-sibling::tr)[1]") is not None
    page.goto("http://127.0.0.1:8000/tests")

    page.click("(//tr[@class='testRow_12']/following-sibling::tr//button)[4]")

    page.close()
    context.close()
    browser.close()


@mark.skip(reason="codegen is skipped")
def test_new_testcase():
    with sync_playwright() as playwright:
        run(playwright)
