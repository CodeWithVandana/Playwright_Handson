import pytest
from playwright.sync_api import expect,Playwright,Page


def test_window_popup(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()

    parent_page = context.new_page()
    parent_page.goto("https://testautomationpractice.blogspot.com/p/download-files_25.html")
    #register an event

    parent_page.on("page",lambda page : page.wait_for_load_state())
    parent_page.wait_for_timeout(4000)
    parent_page.locator("button:has-text('New Tab')").click()
    parent_page.wait_for_timeout(4000)

    all_pages = context.pages
    print("no of pages:",len(all_pages))
    print("no of tabs:",all_pages[0].url)
    print("no of tabs:", all_pages[1].url)

    child_page = all_pages[0]
    print("no of tabs:",child_page.url)


