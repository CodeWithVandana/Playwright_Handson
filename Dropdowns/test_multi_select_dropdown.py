from playwright.sync_api import Page,expect
import pytest

def test_multiple_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")


    #3 ways to select option from dropdown
    #1 by label

    page.locator("#colors").select_option(["Red","Green","Blue"])
    #page.locator("#color").select_option(label = ["Red", "Green", "Blue"])

    #2 by value
    page.locator("#colors").select_option(value = ["Red","Green"])
    #3 index
    page.locator("#colors").select_option(index = [1,3,4])

    dropdown = page.locator("#colors>option")
    expect(dropdown).to_have_count(7)

    #check

