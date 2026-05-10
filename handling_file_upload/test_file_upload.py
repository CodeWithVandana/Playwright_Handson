from playwright.sync_api import Page, expect
import pytest

@pytest.mark.skip
def test_fileupload(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #single file uploads
    page.locator("#singleFileInput").set_input_files("D:\\PlaywrightAutomation\\uploads\\Salary_Slip_Diellor_January_2026.docx")
    page.locator("//button[normalize-space()='Upload Single File']").click()
    expect(page.locator("#singleFileStatus")).to_contain_text(".docx")
    print("file upload success")
    page.wait_for_timeout(5000)


def test_fileupload_multiple_files(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    files=["uploads\\Salary_Slip_Diellor_January_2026.docx","uploads\\Self Introduction.docx"]
    page.locator("#multipleFilesInput").set_input_files(files)
    page.locator("form[id='multipleFilesForm'] button[type='submit']").click()
    page.wait_for_timeout(5000)
