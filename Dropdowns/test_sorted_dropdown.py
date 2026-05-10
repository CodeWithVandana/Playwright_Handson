from playwright.sync_api import Page,expect
import pytest

def test_multiple_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

# unsorted
    drop_color = page.locator("#colors>option")
    drop_animals = page.locator("#animals>option")

    color_text = [text.strip() for text in drop_color.all_text_contents()]


    original_list = color_text.copy()
    sorted_list = sorted(color_text)
    print(original_list)
    print(sorted_list)

    if original_list == sorted_list:
        print("sorted list is same")
        #assert True
    else:
        print("not sorted list is same")
        #assert False

#sorted
    drop_animals = page.locator("#animals>option")

    animal_text = [text.strip() for text in drop_animals.all_text_contents()]

    original_list = animal_text.copy()
    sorted_list = sorted(animal_text)

    print(original_list)
    print(sorted_list)


