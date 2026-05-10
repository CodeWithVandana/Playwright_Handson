from playwright.sync_api import Page,expect
import pytest

def test_staticWebTable(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    #locating table
    static_table = page.locator("table[name=BookTable] tbody")
    expect(static_table).to_be_visible()

    #1 count rows
    rows = static_table.locator("tr")  # this is equal to table[name=BookTable] tbody tr
    row_count = rows.count()
    print(row_count)
    expect(rows).to_have_count(row_count)

    #2. count number of columns
    column = rows.locator("th") # this is equal to table[name=BookTable] tbody tr th
    col_count = column.count()
    print(col_count)
    expect(column).to_have_count(col_count)

    #3. read all the data from 2nd row
    second_innertext = rows.nth(2).locator("td")
    sec_row_text = second_innertext.all_inner_texts()
    print(sec_row_text)
    expect(second_innertext).to_have_text(['Learn Java', 'Mukesh', 'Java', '500'])

    for text in sec_row_text:
        print(text)

    #read all the data from the table exclude header,
    all_row_text = rows.all()

    # for row in all_row_text:
    #     cols = row.locator("td").all_inner_texts()
    #     print(cols)
    #
    # #4. print book names written by mukesh
    # for row in all_row_text[1:]:
    #     auth_name = row.locator("td").nth(1).inner_text()
    #     #print(auth_name)
    #
    #     if auth_name == "Mukesh":
    #         bookname = row.locator("td").nth(0).inner_text()
    #         print(f"{auth_name} \t {bookname}")

    # caculate total of book price and compare with expected price
    total_price = 0
    for row in all_row_text[1:]:
        price = row.locator("td").nth(3).inner_text()
        print("oiuytgfdghjkjhgf",price)
        total_price = total_price + int(price)
    print(total_price)



