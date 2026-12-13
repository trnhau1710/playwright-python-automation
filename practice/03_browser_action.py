from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com/")

    username = page.locator("//input[@placeholder='Username']")

    # username.fill("standard_user")
    username.press_sequentially("standard_user", delay=100) #thay vi fill mot lan thi co the nhap tung chu

    # print("username before clearance: " + username.input_value())

    # username.clear()

    # print("username after clearance: " + username.input_value())

    password = page.locator("//input[@placeholder='Password']")

    # password.fill("secret_sauce")

    password.press_sequentially("secret_sauce",delay=100)

    # Nhan enter de dang nhap

    password.press("Enter")

    print("url: " + page.url)

    # Thuc hien chon dropdown
    sort_dropdown = page.get_by_label('Sort products')

    sort_dropdown.select_option(label='Price (low to high)')

    # Thuc hien them san pham vao gio hang
    add_to_cart = page.locator("#add-to-cart-sauce-labs-bike-light")

    add_to_cart.click()

    # Lay so luong san pham trong gio hang
    number_of_items = page.locator("//div[@id='shopping_cart_container']//a[@class='shopping_cart_link']//span[@class='shopping_cart_badge']").inner_text()

    print("Cart item quantity: " + number_of_items)

    page.wait_for_timeout(5000)

    # Open Cart
    cart = page.locator("//div[@id='shopping_cart_container']//a[@class='shopping_cart_link']")

    cart.click()

    print("Cart URL: " + page.url)

    # Remove Product

    rm_button = page.locator("//div[@class='cart_item_label']//div[@class='item_pricebar']//button[@id='remove-sauce-labs-bike-light']")

    rm_button.click()

    print('Clicked remove product')

    page.wait_for_timeout(3000)

    #In so luong san pham con lai
    list_product = page.locator(".cart_item")

    quantity = 0
    if list_product.count() > 0:
        list_quantity = page.locator(".cart_quantity").inner_text()

        for i in range(list_product.count()):
            quantity = quantity + int(list_quantity[i])

        print("So luong san pham con lai: " + str(quantity))
    else:
        print("So luong san pham con lai: 0 ")

    # CLose


    context.close()

    browser.close()