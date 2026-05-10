from playwright.sync_api import Page
from ai.pages.base_page import BasePage


class HomePage(BasePage):
    """Page object for Demoblaze home page."""

    # Selectors - use text-based and fallback options
    LOGIN_LINK = "a:has-text('Log in'):nth-of-type(1)"
    LOGIN_LINK_ALT = "#login2"
    LOGOUT_LINK = "a:has-text('Log out')"
    LOGOUT_LINK_ALT = "#logout2"
    WELCOME_MESSAGE = "a:has-text('Welcome')"  # Usually contains "Welcome <username>"
    NAV_BAR = "nav.navbar"

    def __init__(self, page: Page):
        super().__init__(page)

    def click_login_link(self):
        """Click on the login link in the navigation bar."""
        try:
            self.click(self.LOGIN_LINK)
        except Exception:
            self.click(self.LOGIN_LINK_ALT)

    def click_logout_link(self):
        """Click on the logout link in the navigation bar."""
        try:
            self.click(self.LOGOUT_LINK)
        except Exception:
            self.click(self.LOGOUT_LINK_ALT)

    def is_logout_link_visible(self) -> bool:
        """Check if the logout link is visible."""
        return self.is_visible(self.LOGOUT_LINK) or self.is_visible(self.LOGOUT_LINK_ALT)

    def is_login_link_visible(self) -> bool:
        """Check if the login link is visible."""
        return self.is_visible(self.LOGIN_LINK) or self.is_visible(self.LOGIN_LINK_ALT)

    def get_welcome_message(self) -> str:
        """Get the welcome message text."""
        try:
            return self.get_text(self.WELCOME_MESSAGE)
        except Exception:
            return ""

    def wait_for_logout_link(self, timeout: int = 10000):
        """Wait for logout link to be visible."""
        try:
            self.wait_for_selector(self.LOGOUT_LINK, timeout=timeout)
        except Exception:
            self.wait_for_selector(self.LOGOUT_LINK_ALT, timeout=timeout)

    def wait_for_login_link(self, timeout: int = 10000):
        """Wait for login link to be visible."""
        try:
            self.wait_for_selector(self.LOGIN_LINK, timeout=timeout)
        except Exception:
            self.wait_for_selector(self.LOGIN_LINK_ALT, timeout=timeout)






