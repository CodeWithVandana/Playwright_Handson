from playwright.sync_api import Page,expect
import pytest

def test_dynamicWebTable(page:Page):
    page.goto("https://practice.expandtesting.com/dynamic-table")

    table = page.locator("table.table tbody")

    #all rows from table in list
    rows = table.locator("tr").all()

    cpu_load = ""
    for row in rows:
        process_name = row.locator("td").nth(0).inner_text()
        if process_name == "Chrome":
            cpu_load = row.locator("td:has-text('%')").inner_text()
            print("cpu load for chrome",cpu_load)
            break

    expect(page.locator("#chrome-cpu")).to_contain_text(cpu_load)
    page.wait_for_timeout(3000)



''