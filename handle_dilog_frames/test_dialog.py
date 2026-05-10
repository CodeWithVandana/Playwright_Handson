from playwright.sync_api import Page,expect
import pytest

@pytest.mark.skip
def test_simple_alert(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    #we capture/registering the dialog event - first step
    def handle_alert(dialog):
        dialog.accept()

    page.on("dialog", handle_alert)
    page.wait_for_timeout(3000)

    page.locator("#alertBtn").click()  #we clicking on the button to open dialg

    page.wait_for_timeout(6000)

@pytest.mark.skip
def test_simplealert(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    #appproach 2
    #we capture/registering the dialog event - first step using lambda function

    page.on("dialog", lambda dialog : dialog.accept())
    page.wait_for_timeout(3000)

    page.locator("#alertBtn").click()  #we clicking on the button to open dialog
    page.wait_for_timeout(6000)

@pytest.mark.skip
def test_confirmation_alert(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    #appproach 1
    #we capture/registering the dialog event - first step using lambda function

    #this is to click ok
    #page.on("dialog", lambda dialog : dialog.accept())
    #this is to click cancel
    page.on("dialog", lambda dialog : dialog.dismiss())
    page.wait_for_timeout(3000)

    page.locator("#confirmBtn").click()  #by clicking on the button to open dialog
    page.wait_for_timeout(6000)

    text = page.locator("#demo").inner_text()
    print("success text ========",text)

    #expect(page.locator("#demo")).to_have_text("You pressed OK!")
    expect(page.locator("#demo")).to_have_text("You pressed Cancel!")

def test_prompt_alert(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    page.on("dialog",lambda dialog : dialog.accept("Sihi"))

    page.locator("#promptBtn").click()

    text = page.locator("#demo").inner_text()
    print("prompt message ========",text)

    expect(page.locator("#demo")).to_have_text("Hello Sihi! How are you today?")