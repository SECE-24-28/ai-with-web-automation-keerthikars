from playwright.sync_api import sync_playwright

def fetch_page(url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(url)

        title = page.title()

        headers = page.evaluate("""
            () => Array.from(document.querySelectorAll('h1, h2, h3'))
                     .map(h => h.innerText)
        """)

        browser.close()

        return {
            "title": title,
            "headers": headers
        }