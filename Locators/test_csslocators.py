import pytest
from playwright.sync_api import Page,expect

def test_verify_CSSlocator(page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    #tag#id
    #page.locator("input#small-searchterms").fill("T-Shirt")
    #or we can skip tag
    #page.locator("#small-searchterms").fill("T-Shirt")

    # tag.class
    #page.locator("input.search-box-text").fill("T-Shirt")
    #page.wait_for_timeout(3000)

    #tag[attribute=vlue]
    #page.locator("input[name=q]").fill("T-Shirt")
    #page.wait_for_timeout(3000)

    # tag.class[attribute=value]
    page.locator("input.search-box-text[value='Search store']").fill("T-Shirt")
    page.wait_for_timeout(3000)
