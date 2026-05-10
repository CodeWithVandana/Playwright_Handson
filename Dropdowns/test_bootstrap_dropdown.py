from playwright.sync_api import Page,expect
import pytest

def test_bootstrap_dropdown(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    #login page
    page.locator("//input[@placeholder='Username']").fill("Admin")
    page.locator("//input[@placeholder='Password']").fill("admin123")
    page.locator("button[type='submit']").click()

    #click PIM
    page.get_by_text("PIM").click()

    #click on job title
    page.locator("form i").nth(2).click() #this will open options from the dropdown
    page.wait_for_timeout(3000)

    #capture all the options from dropdown
    options = page.locator("div[role='listbox'] span")
    count = options.count()
    print("number of count",count)

    expect(options).to_have_count(count)

    print("all text", options.all_text_contents())

    page.wait_for_timeout(3000)
#to print the values one by one
    for i in range(count):
        print(options.nth(i).text_content())

#to select specific option from the dropdown

    for i in range(count):
        text = options.nth(i).inner_text()
        if text=="Automaton Tester" :
            options.nth(i).click()

            print("option cicked")
            break

    page.wait_for_timeout(3000)


