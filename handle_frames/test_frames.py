from playwright.sync_api import Page, expect
import pytest

def test_frames(page:Page):
    page.goto("https://demo.automationtesting.in/Frames.html")

    frames = page.frames  #list of frames
    print("number of frames =",len(frames))

    #option1 to get the frame using css selector
    frame1 = page.frame_locator("#singleframe")

    # #option 2 to get the frame using url
    frame1  = page.frame(url="https://demo.automationtesting.in/SingleFrame.html")
    inputbox = frame1.locator("//input[@type='text']")
    inputbox.fill("Welcome")
    page.wait_for_timeout(3000)
    
    expect(inputbox).to_have_value("Welcome")
    #
    # # option 3 to get the frame by frame name attribute
    # frame1 =page.frame("SingleFrame")