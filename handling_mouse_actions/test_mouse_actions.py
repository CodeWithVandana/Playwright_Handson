
from playwright.sync_api import Page, expect
import pytest


@pytest.mark.skip
def test_mousehover(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    pointme = page.locator(".dropbtn")
    pointme.hover()

    laptop = page.locator(".dropdown-content a").nth(1)
    laptop.hover()

    page.wait_for_timeout(3000)

@pytest.mark.skip
def test_rightclick(page:Page):
    page.goto("https://swisnl.github.io/jQuery-contextMenu/demo.html")

    button = page.locator(".context-menu-one")
    page.wait_for_timeout(3000)
    button.click(button="right") # perform right click actions - right, left , middle

    page.wait_for_timeout(3000)

@pytest.mark.skip
def test_doublechick(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    buttoncopy = page.locator("//button[normalize-space()='Copy Text']")
    buttoncopy.dblclick()
    page.wait_for_timeout(3000)

    field2 = page.locator("#field2")
    expect(field2).to_have_value("Hello World!")

def test_draganddrop(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #manuaal drag and drop using hover method
    sourse= page.locator("#draggable")
    target = page.locator("#droppable")

    # sourse.hover()
    # page.mouse.down()
    # target.hover()
    # page.mouse.up()

    sourse.drag_to(target)

    page.wait_for_timeout(3000)
