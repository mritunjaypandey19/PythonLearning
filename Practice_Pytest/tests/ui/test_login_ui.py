import pytest
from pages.login_page import LoginPage

@pytest.mark.ui
def test_valid_login(page, logger):
    logger.info("Running UI test: valid login")
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")
     # Assert user lands on inventory page
    assert "inventory" in page.url

@pytest.mark.ui
def test_invalid_login(page, logger):
    logger.info("Running UI test: invalid login")
    login_page = LoginPage(page)
    login_page.login("wrong_user", "wrong_pass")
    error = login_page.get_error_message()
    assert "Epic sadface" in error
    logger.info(f"Error message displayed: {error}")
    
