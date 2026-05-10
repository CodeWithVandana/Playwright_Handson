from playwright.sync_api import Page,expect

def test_verifypageurl(page:Page):  #page is a built-in fixture , page is part of Page class
    page.goto("https://tutorialsninja.com/demo/")  #passing url
    expect(page).to_have_url("https://tutorialsninja.com/demo/") #expect is function in which we pass page fixture #expected url
# By default playwright will run in headless mode where we do not see any GUI, but if we run as headed it will dispaly the GUI
    myurl = page.url  # to get the current url
    print(myurl)
def test_verifytitle(page:Page):
    page.goto("https://tutorialsninja.com/demo/")
    expect(page).to_have_title("Your Store")  #to get the title
    mytitle = page.title() # to get the page title
    print(mytitle)
