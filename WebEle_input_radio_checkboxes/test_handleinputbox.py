import pytest
from playwright.sync_api import Page,expect

def test_handle_inputbox(page:Page):
     page.goto("https://testautomationpractice.blogspot.com/")
     text_box = page.locator("input#name")

     #visibility and enabled or not
     expect(text_box).to_be_visible()
     expect(text_box).to_be_enabled()

     #check the attribute of the name
     expect(text_box).to_have_attribute("maxlength","15")

     #get an attribute of the element
     max_length = text_box.get_attribute("maxlength")
     print("max length of inputbox", max_length)

     #fill the textbox
     text_box.fill("Vandana")

     page.wait_for_timeout(3000)
     #get the input value of inputbox
     enteredvalue = text_box.input_value()
     print("enteredvalue", enteredvalue)
