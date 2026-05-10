from playwright.sync_api import Playwright,Page,expect
import pytest
from pytest_playwright.pytest_playwright import playwright


def test_browser_context(playwright:Playwright):
    #approach1
    # chromium = playwright.chromium
    # context = chromium.launch(headless=True)

    #Approaach2 in single line
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()

    page1 = context.new_page()
    page2 = context.new_page()

    page1.goto("https://swisnl.github.io/jQuery-contextMenu/demo.html", timeout=60000)
    # expect(page1).to_have_title("Google")


    page2.goto("https://testautomationpractice.blogspot.com/p/download-files_25.html", timeout=60000)
    # expect(page2).to_have_title("InMotion Hosting")
    # page2.wait_for_timeout(3000)


