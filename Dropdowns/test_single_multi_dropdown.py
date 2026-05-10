from playwright.sync_api import Page,expect
import pytest

def test_singledropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # #3 ways to select option from dropdown
    # #1 by label
    # page.locator("#country").select_option(label="India")
    # #page.locator("#country").select_option("India")
    # page.wait_for_timeout(3000)
    #
    # #2 by value
    # page.locator("#country").select_option(value="germany")
    # #page.locator("#country").select_option("germany")
    # page.wait_for_timeout(3000)
    #
    # #3 by index
    # page.locator("#country").select_option(index=3)

    dropdown = page.locator("#country>option")
    expect(dropdown).to_have_count(10)

    option_text = [text.strip() for text in dropdown.all_text_contents()]
    print(option_text)

    for i in option_text:
        print(i)