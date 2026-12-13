#import
from playwright.sync_api import sync_playwright

#goi voi bien p
with sync_playwright() as p:
    #launch trinh duyet
    browser = p.chromium.launch(headless=False)

    # tao phien
    context = browser.new_context()

    # tao trang
    page = context.new_page()

    # redirect den trang do
    page.goto("https://www.saucedemo.com/")


    #=================== Kieu 1: Lay theo locator==============================

    # lay username
    username = page.locator("#user-name")

    # lay password
    password = page.locator("#password")

    login_button = page.locator("#login-button")


    #=================== Input ==============================
    username.fill("standard_user")
    password.fill("secret_sauce")

     # in ra
    print("Lay username voi locator: " + username.input_value() + "\n")
    print("Lay password voi locator: " + password.input_value() + "\n")
    
    #=================== Action click ==============================
    login_button.click()

    #=================== Print URL ==============================
    print("URL: " + page.url)

    page.wait_for_timeout(10000)

    context.close()

    browser.close()