import pytest
from playwright.sync_api import expect,Playwright,Page


def test_window_popup(playwright:Playwright):
    browser = playwright.chromium.launch(headless = False)
    context = browser.new_context( record_video_dir="video/",record_video_size={"width":1024,"height":768})
    page=context.new_page()

    page.goto("https://demoblaze.com/")
    page.locator("#login2").click()
    page.locator("#loginusername").fill("pavanol")
    page.locator("#loginpassword").fill("test@123")
    page.locator("button:has-text('Log in')").click()
    page.wait_for_timeout(3000)

    expect(page.locator("#logout2")).to_be_visible()
    context.close()
    browser.close()



