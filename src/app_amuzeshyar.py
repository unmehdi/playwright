from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='chrome', headless=False)
    page = browser.new_page()

    page.goto('https://stdn.iau.ir/Student/')
    # page.locator('text=').click()
    page.locator("#user").type('Enter your code', delay=200)
    page.locator("#pass").type('mehdi11', delay=200)








    page.pause()