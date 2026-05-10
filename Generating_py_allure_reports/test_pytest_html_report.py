from playwright.sync_api import Playwright,Page,expect


def test_title(page: Page):
    page.goto("https://google.com")
    expect(page).to_have_title("Google")

def test_url(page: Page):
    page.goto("https://demowebshop.tricentis.com/")
    expect(page).to_have_title("Demo Web Shop")
 
def test_orange_title(page: Page):
    page.goto("https://orangehrm.com/")
    expect(page).to_have_title("Orange HRM")
