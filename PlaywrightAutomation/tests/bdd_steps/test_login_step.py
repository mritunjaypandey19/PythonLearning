import pytest
import asyncio
from pytest_bdd import given, when, then, scenarios
from playwright.async_api import Page
from tests.pages.login_page import LoginPage

scenarios("../bdd_features/test_login.feature")

@pytest.fixture
async def login_page(page:Page):
    return LoginPage(page)

@given("I am on the login page")
async def open_login_page(page: Page, login_page: LoginPage):
    await page.goto("https://example.com/login")

@when('I log in with username "testuser" and password "password123"')
async def login_user(page: Page, login_page: LoginPage):
    await login_page.login("testuser", "password123")

@then("I should see the dashboard page")
async def verify_dashboard(page: Page, login_page: LoginPage):
    assert await login_page.is_dashboard_visible()
    

@when('I log in with username "invaliduser" and password "wrongpassword"')
async def login_invalid_user(page: Page, login_page: LoginPage):
    await login_page.login("invaliduser", "wrongpassword")

@then('I should see an error message "Invalid username or password"')
async def verify_error_message(page: Page, login_page: LoginPage):
    assert await login_page.get_error_message() == "Invalid username or password"

