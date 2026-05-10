import pytest
from playwright.sync_api import expect,Playwright,Page
import time
import datetime



def test_window_popup(page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    # timestamp = str(int(time.time()))
    # #page screenshot approach 1
    # page.screenshot(path=f"screentshot/homepage{timestamp}.png")
# approach 2
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    page.screenshot(path=f"screentshot/homepage{timestamp}.png")

    #full screenshot
    page.screenshot(path=f"screentshot/homepage{timestamp}.png",full_page=True)

    #particular element
    logo = page.locator(".header-logo")
    logo.screenshot(path=f"screentshot/homepage{timestamp}.png")