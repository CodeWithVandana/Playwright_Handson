from playwright.sync_api import Page, expect
import pytest
import os

def test_filedownload(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/download-files_25.html")
    page.locator("#inputText").fill("hello world")
    page.locator("#generateTxt").click()

    # #Approach1 by creating user defined function
    # def handle_download(download):#register event
    #     download.save_as("downloads/testfile.txt")
    #
    # page.on("download",handle_download)

    #approach 2 by lambda function
    page.on("download",lambda download: download.save_as("downloads/testfile.txt"))
    page.locator("#txtDownloadLink").click()
    page.wait_for_timeout(5000)

    if os.path.exists("downloads/testfile.txt"):
        print("file exists")
    else:
        print("file not exists")

