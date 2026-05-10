from lib2to3.fixes.fix_input import context

from playwright.sync_api import Playwright, Page,expect
import pytest

@pytest.mark.skip
def test_auth(page:Page):
    page.goto("https://admin:admin@the-internet.herokuapp.com/basic_auth")
    page.wait_for_load_state()
    expect(page.locator("text=Congratulations")).to_be_visible()
    page.wait_for_timeout(3000)


def test_window_popup(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(http_credentials={"username":"admin","password":"admin"})
    page  = context.new_page()

    page.goto("https://the-internet.herokuapp.com/basic_auth")
    page.wait_for_load_state()
    expect(page.locator("text=Congratulations")).to_be_visible()
    page.wait_for_timeout(3000)