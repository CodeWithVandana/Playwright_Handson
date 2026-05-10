import pytest
from playwright.sync_api import Page,expect


def test_handle_inputbox(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")


    #to select single checkbox
    #sun_check = page.get_by_label("Sunday")
    #sun_check.check()

    #to store all the checkboxes in on list and count the checkbox
    days = ["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
    checkboxes = []

    #for days in days:
     #   checkbox = page.get_by_label(days)
      #  checkboxes.append(checkbox)

    #the above for loop can be return in single line
    checkboxes = [page.get_by_label(day) for day in days]
    print("total no. of checkboxes",len(checkboxes))

    indexes = [1, 3, 6]

    for i in indexes:
        checkboxes[i].check()
        expect(checkboxes[i]).to_be_checked()
        page.wait_for_timeout(3000)

    # #select all the checkboxes and asseert each check box is selected
    # for checkbox in checkboxes:
    #     checkbox.check()
    #     expect(checkbox).to_be_checked()
    #     print("checkbos is checked",checkbox.is_checked())
    #
    # page.wait_for_timeout(3000)
    #
    # #deselect last 3 checkboxes
    # for checkbox in checkboxes[-3:]:
    #     checkbox.uncheck()
    #     expect(checkbox).not_to_be_checked()
    #
    # #if unchecked check it if checked uncheck it
    # for checkbox in checkboxes:
    #     if checkbox.is_checked():
    #         checkbox.uncheck()
    #         expect(checkbox).not_to_be_checked()
    #     else:
    #         checkbox.check()
    #         expect(checkbox).to_be_checked()
    #
    #         page.wait_for_timeout(3000)

    weekday = "Friday"

    for label in checkboxes:
        if label==weekday:
            label.check()
            expect(label).to_be_checked()
    page.wait_for_timeout(3000)



