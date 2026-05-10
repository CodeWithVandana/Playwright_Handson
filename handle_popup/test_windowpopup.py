import pytest
from playwright.sync_api import expect
from pytest_playwright.pytest_playwright import Playwright, browser


def test_window_popup(playwright:Playwright):

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()

    page = context.new_page()
    page.goto("https://testautomationpractice.blogspot.com/p/download-files_25.html")
    # before getting the window popup we need to capture th event

    page.on("popup",lambda popup:popup.wait_for_load_state())
    page.locator("#PopUp").click()

    page.wait_for_timeout(3000)

    all_pages = context.pages
    print("no of pages:",len(all_pages),all_pages)

    for pw in all_pages:
        title = pw.title()
        print(pw.url)

        if "Playwright" in title:
            pw.locator(".getStarted_Sjon").click()
            pw.wait_for_timeout(3000)
            expect(pw).to_have_title("Installation | Playwright")
            pw.close()

    page.wait_for_timeout(3000)
    context.close()
    browser.close()

        # if "Selenium" in title:
        #     pw.locator(".getStarted_Sjon").click()
        #     pw.wait_for_timeout(3000)
        #     expect(pw).to_have_title("Selenium")




