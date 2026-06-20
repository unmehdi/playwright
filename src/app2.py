from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='chrome', headless=False)
    page = browser.new_page()
   
    page.goto('https://www.filimo.com/')
    page.get_by_role("link", name="جستجو").click()
    #page.locator("[data-test-id=\"search-input\"]").fill('اکشن')
    search_btn = page.locator("[data-test-id=\"search-input\"]")
    search_btn.click()
    search_btn.type('هزار و یک شب', delay=200)
    search_btn.press('Enter')


    page.pause()