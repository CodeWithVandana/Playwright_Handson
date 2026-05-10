#
# valid - success - passed
# valid - vnsuccess - failed
# invalid - success - failed
# invalid - unsuccess - passed
import openpyxl
import pytest
from playwright.sync_api import expect, Playwright, Page
import csv

login_data = []

workbook = openpyxl.load_workbook("testdata/data.xlsx")
sheet = workbook.active
#reading data from Excel
for row in sheet.iter_rows(min_row=2,values_only=True):
    email,password,validity = row
    login_data.append((str(email or ""), str(password or ""), str(validity or "")))

@pytest.mark.parametrize("email,password,validity", login_data)
def test_multiole_dataset(email,password,validity, page: Page):
    page.goto("https://demowebshop.tricentis.com/login")

    #fill the login form
    page.locator("#Email").fill(email)
    page.locator("#Password").fill(password)
    page.locator("input[value='Log in']").click()
    page.wait_for_timeout(10000)

    #validation
    if validity == "valid":
        logout_test = page.locator("a[href='/Logout']")
        expect(logout_test).to_be_visible(timeout=5000)
    else:
        error_message = page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=5000)
        expect(page).to_have_url("https://demowebshop.tricentis.com/login")



