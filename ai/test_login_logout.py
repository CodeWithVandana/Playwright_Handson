import pytest
from playwright.sync_api import sync_playwright
from ai.pages.home_page import HomePage
from ai.pages.login_page import LoginPage


def test_login_logout():
    """Test complete login and logout flow on Demoblaze."""
    url = "https://www.demoblaze.com/index.html"
    username = "pavanol"
    password = "test@123"

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            # Step 1: Open the URL
            home_page = HomePage(page)
            home_page.goto(url)

            # Wait for page to load
            page.wait_for_load_state("domcontentloaded")
            page.wait_for_timeout(2000)  # Additional wait for dynamic elements

            # Step 2: Click on the "Log in" link
            home_page.click_login_link()

            page.wait_for_timeout(1000)  # Wait for modal to appear

            # Step 3 & 4: Enter username and password
            login_page = LoginPage(page)
            login_page.login(username, password)

            page.wait_for_timeout(2000)  # Wait for login to complete

            # Step 5: Wait for logout link to appear (indicates successful login)
            home_page.wait_for_logout_link(timeout=10000)

            # Step 6: Verify "Log out" link is visible
            assert home_page.is_logout_link_visible(), "Log out link should be visible after login"

            # Step 7: Verify welcome message contains username
            welcome_text = home_page.get_welcome_message()
            assert "pavanol" in welcome_text, f"Welcome message should contain 'pavanol', got: {welcome_text}"

            # Step 8: Click on the "Log out" link
            home_page.click_logout_link()

            page.wait_for_timeout(1000)  # Wait for logout to complete

            # Step 9: Wait and verify "Log in" link is visible again
            home_page.wait_for_login_link(timeout=10000)
            assert home_page.is_login_link_visible(), "Log in link should be visible after logout"

        finally:
            browser.close()


