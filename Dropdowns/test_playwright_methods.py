from playwright.sync_api import Page,expect
import pytest

def test_playwrightmethods(page:Page):
    page.goto("https://demowebshop.tricentis.com/")


    #1  inner_text() vs text_contents()
    products = page.locator(".product-title")
    count = products.count()

    # for i in range(count):
    #     inner_text = products.nth(i).inner_text()
    #     print(inner_text)
    #
    #     text_content = products.nth(i).text_content().strip()
    #     print(text_content)
    #
    # #inner_text() vs text_contents()
    # print(products.nth(1).inner_text())
    #
    # print(products.nth(1).text_content())

# 2 all_inner_text() vs all_text_contents()
    print(products.all_inner_texts())

    all_text = products.all_text_contents()
    all_text = [text.strip() for text in products.all_text_contents()]
    print(all_text)

# 3 all()

    product_locator = products.all()
    print(product_locator[2].inner_text())

    # for product in product_locator:
    #     print(product.inner_text())

        #or
    for i in range(len(product_locator)):
        print(product_locator[i].inner_text())


