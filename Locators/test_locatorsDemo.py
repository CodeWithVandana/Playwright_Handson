import time

from openpyxl.worksheet import page
from playwright.sync_api import Page, expect
import re

##page.get_by_alt_text - usually we use for image with alt attribute
def test_verify_pwlocators(page:Page):
    '''page.goto("https://demo.nopcommerce.com/")
    #time.sleep(3)
    page.wait_for_timeout(5000)  #5 sec
    logo = page.get_by_alt_text("nopCommerce demo store")
    expect(logo).to_be_visible()

#page.get_by_text()
    #text = page.get_by_text("Welcome to our store")
    #print(text)
    expect(page.get_by_text("Welcome to our store")).to_be_visible()  # full text
    expect(page.get_by_text("Welcome to")).to_be_visible()  # partial text
    expect(page.get_by_text(re.compile("Welcome to our store"))).to_be_visible()'''
#page.get_by_role()
    page.goto("https://demo.nopcommerce.com/register?returnUrl=%2F")
    expect(page.get_by_role(role="heading",name = "Register")).to_be_visible()

#page.get_by_label()

    page.get_by_label("First name").fill("vandana")
    page.get_by_label("Last name").fill("mallaiah")
    page.wait_for_timeout(5000)

# page.get_by_placeholder
    page.get_by_placeholder("Search store").fill("vandana")

#page.get_by_title()
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    expect(page.get_by_title("Home page link")).to_have_text("Home") #assertion
    expect(page.get_by_title("HyperText Markup Language")).to_have_text("HTML")
    page.wait_for_timeout(5000)# assertion

#page.get_by_testid()
    expect(page.get_by_test_id("edit-profile-btn")).to_have_text("Edit Profile")