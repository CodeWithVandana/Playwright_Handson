#
# valid - success - passed
# valid - vnsuccess - failed
# invalid - success - failed
# invalid - unsuccess - passed

import pytest
from playwright.sync_api import expect, Playwright, Page

login_test_data = [ ("laura.taylor1234@example.com","test123","valid"),
                    ("invaliduser@example.com","test321","invalid")
                    ,("validuser@example.com","testxyz","invalid")
                    ,("","","invalid") ]

@pytest.mark.parametrize("email,password,validity",login_test_data)
def test_multiole_dataset(email,password,validity, page: Page):
    page.goto("https://demowebshop.tricentis.com/login")

    #fill the login form
    page.locator("#Email").fill(email)
    page.locator("#Password").fill(password)
    page.locator("input[value='Log in']").click()

    #validation
    if validity == "valid":
        logout_test = page.locator(".ico-logout")
        expect(logout_test).to_be_visible(timeout=5000)
    else:
        error_message = page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=5000)
        expect(page).to_have_url("https://demowebshop.tricentis.com/login")




