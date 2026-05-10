import pytest
from click import echo_via_pager
from playwright.sync_api import Page,expect

def test_handle_inputbox(page:Page):
     page.goto("https://testautomationpractice.blogspot.com/")
     male_radio = page.locator("#male")

     #visibility and enable or not
     expect(male_radio).to_be_visible()
     expect(male_radio).to_be_enabled()

      #radio button should not be checked by default
     expect(male_radio).not_to_be_checked()

     #select/check radio button
     male_radio.check()
     
     page.wait_for_timeout(3000)
     #male radion should be checked
     expect(male_radio).to_be_checked()
