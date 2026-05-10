from playwright.sync_api import Page, expect
import pytest

def test_frames(page:Page):
    page.goto("https://demo.automationtesting.in/Frames.html")

    frames = page.frames  #list of frames
    print("number of frames =",len(frames))

    framenested = page.frame(url = "https://demo.automationtesting.in/MultipleFrames.htmll")

    page.wait_for_timeout(3000)

    #
    # frame2 = page.locator("https://demo.automationtesting.in/MultipleFrames.html")
    # child_frame= frame2.child_frame
    # print("number of child frames =",len(child_frame))
