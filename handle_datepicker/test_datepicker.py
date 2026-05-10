from playwright.sync_api import Page,expect
import pytest


def selectdate(page,target_year,taarget_month,target_date,is_future):


    while True:
        current_month = page.locator(".ui-datepicker-month").text_content()
        current_year = page.locator(".ui-datepicker-year").text_content()

        if current_month==taarget_month and current_year==target_year:
            break
        if is_future==True:
            page.locator(".ui-datepicker-next").click()
        else:
            page.locator(".ui-datepicker-prev").click()

    all_date = page.locator(".ui-datepicker-calendar td").all()

    for dt in all_date:
        date_text = dt.inner_text()
        if date_text == target_date:
            dt.click()
            break



def test_paginationtable(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #1. by input date using fill
    date_input = page.locator("#datepicker")
    # date_input.fill("02/25/2021")
    #
    # page.wait_for_timeout(3000)
    # expect(date_input).to_have_value("02/25/2021")

    #using user defined function
    is_future = False
    year = "2024"
    month = "December"
    date = "15"

    date_input.click()
    selectdate(page,year,month,date,is_future)
    print(date_input.inner_text())
    expect(date_input).to_have_value("12/15/2024")






