from playwright.sync_api import Page,expect
import pytest

@pytest.mark.skip
def test_paginationTable(page:Page):
    page.goto(
        "https://datatables.net/examples/basic_init/zero_configuration.html",
        timeout=60000
    )
    has_more_pages = True

    while has_more_pages:
        rows = page.locator("#example tbody tr").all()
        for row in rows:
            print(row.inner_text())

        page.wait_for_timeout(3000)

        next_button = page.locator("button[aria-label='Next']")
        is_disabled = next_button.get_attribute("class")

        page.wait_for_timeout(300)

        if "disabled" in is_disabled:
            has_more_pages = False
        else:
            next_button.click()

def test_filter(page:Page):
    page.goto(
        "https://datatables.net/examples/basic_init/zero_configuration.html",timeout=60000)

    dropdown = page.locator("#dt-length-0")
    dropdown.select_option(label="25")

    rows = page.locator("#example tbody tr")
    print("number of rows: ",rows.count())
    expect(rows).to_have_count(25)