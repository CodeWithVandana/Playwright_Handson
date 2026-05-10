from playwright.sync_api import Page
from ai.pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for Demoblaze login modal."""

    # Selectors for login modal - use multiple fallbacks
    USERNAME_INPUT = "#loginusername"
    PASSWORD_INPUT = "#loginpassword"
    LOGIN_BUTTON = "button:has-text('Log in'):nth-of-type(2)"
    LOGIN_BUTTON_ALT = "#logInModal button[onclick*='logIn']"
    LOGIN_MODAL = "#logInModal"

    def __init__(self, page: Page):
        super().__init__(page)

    def wait_for_login_modal(self, timeout: int = 10000):
        """Wait for the login modal to appear."""
        self.wait_for_selector(self.LOGIN_MODAL, timeout=timeout)

    def enter_username(self, username: str):
        """Enter username in the login form."""
        self.fill(self.USERNAME_INPUT, username)

    def enter_password(self, password: str):
        """Enter password in the login form."""
        self.fill(self.PASSWORD_INPUT, password)

    def click_login_button(self):
        """Click the login button."""
        try:
            self.click(self.LOGIN_BUTTON)
        except Exception:
            self.click(self.LOGIN_BUTTON_ALT)

    def login(self, username: str, password: str):
        """Complete login flow."""
        self.wait_for_login_modal()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()



