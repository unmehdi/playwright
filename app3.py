import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(channel="chrome", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.filimo.com/")
    page.get_by_role("link", name="جستجو").click()
    page.locator("[data-test-id=\"search-input\"]").click()
    page.locator("[data-test-id=\"search-input\"]").fill("اکشن")
    page.locator("[data-test-id=\"search-input\"]").press("Enter")
    page.locator("[data-test-id=\"search-input\"]").click()
    page.locator("svg").nth(5).click()

    # ---------------------
    #context.close()
    #browser.close()

    page.pause()

with sync_playwright() as playwright:
    run(playwright)
