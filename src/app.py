from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, channel='chrome')
    page = browser.new_page()
    page.goto('https://divar.ir')


    page.locator('text=اهواز').click()
    page.locator('button', has_text='دیوار من').click()
    page.locator('button', has_text='ورود').click()
    page.fill('input[name=phone]', 'Enter your phone')
    code = input()
    page.fill('input[name=code]', code)
    

    page.pause()