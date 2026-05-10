from playwright.sync_api import Page, expect
import pytest


def test_mousehover(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    input1 = page.locator("#input1")

    #step 1 focuse on input1
    input1.focus()

    #step 2 provide text in input 1
    page.keyboard.insert_text("welcome")
    #3
    page.keyboard.press("Control+A")
    page.keyboard.press("Control+C")
    #4
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")
    #5
    page.keyboard.press("Control+V")

    page.keyboard.press("Tab")
    page.keyboard.press("Tab")

    page.keyboard.press("Control+V")

    input2=page.locator("#input2")
    input3=page.locator("#input3")

    expect(input1).to_have_value("welcome")

    page.wait_for_timeout(5000)
