import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="session")
async def playwright_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.fixture
async def page(playwright_context):
    page = await playwright_context.new_page()
    yield page
    await page.close()
