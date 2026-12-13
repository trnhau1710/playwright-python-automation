from playwright.sync_api import sync_playwright

#Bien p duoc su dung de truy cap cac loai trinh duyet
# Cau lenh with giup quan ly va giai phong cac tai nguyen khi ket thuc
with sync_playwright() as p:

    browser = p.chromium.launch(headless=False) # Cau lenh mo trinh duyet, headless = False co nghia la se hien thi trinh duyet khi chay, True thi khong hien thi

    context = browser.new_context() #tao mot phien trinh duyet doc lap

    page = context.new_page() # Mo mot tab moi trong context

    page.goto("https://www.saucedemo.com/") # Dieu huong den url can kiem thu

    print(page.title()) # In tieu de cua trang ra terminal

    page.wait_for_timeout(3000) # Cho 3 giay de quan sat trinh duyet

    context.close()

    browser.close()
