from pathlib import Path
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=os.getenv("CHROME_PATH"))
    page = browser.new_page()
    page.goto(Path("index.html").resolve().as_uri())
    for width in [360, 1280]:
        page.set_viewport_size(dict(width=width, height=800))
        for i, expected in enumerate(['"Karachi"', 'SGVs', 'tea%20', 'BUILD', 'Words: 4', 'WEBVTT']):
            page.locator('nav button').nth(i).click()
            page.click('#sample')
            assert expected in page.input_value('#out')
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            if i in [1, 2]:
                original = page.input_value('#src')
                page.fill('#src', page.input_value('#out'))
                page.select_option('#mode', 'Decode')
                page.click('#run')
                assert page.input_value('#out') == original
        with page.expect_download() as event:
            page.click('#save')
        assert event.value.suggested_filename.endswith('.vtt')
        for i in [0, 5]:
            page.locator('nav button').nth(i).click()
            page.fill('#src', 'bad data')
            page.click('#run')
            assert page.is_disabled('#save') and page.inner_text('#status')
    browser.close()
    print('All browser checks passed')
