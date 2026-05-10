import pytest
from playwright.sync_api import Page

def test_search_tshirts(page: Page):
    # Step 1: Open the website
    page.goto("http://www.automationpractice.pl/index.php")
    # Step 2: Search for "T-shirts"
    search_box = page.locator("input[name='search_query']")
    search_box.fill("T-shirts")
    search_box.press("Enter")
    # Step 3: Verify product in results
    page.wait_for_selector(".product_list")
    assert page.locator(".product_list .product-name:text('Faded Short Sleeve T-shirts')").is_visible()

