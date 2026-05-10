#code completion : start writting it will automatic code generation
from playwright.sync_api import Page


#code completion : start writting it will automatic code generation
def test_login(page:Page):
    page.goto("https://www.google.com")
    assert "google.com" in page.url