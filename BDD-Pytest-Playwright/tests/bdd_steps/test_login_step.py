from pytest_bdd import scenarios, given, when, then, parsers

scenarios("../bdd_features/test_login.feature")

@given("I am on the login page")
def open_login_page(login_page):
    return login_page

@when(parsers.parse('I log in with username "{username}" and password "{password}"'))
def perform_login(login_page, username, password):
    login_page.login(username, password)

@then("I should see the dashboard")
def verify_dashboard_page(dashboard_page, login_page):
    pass
    # dashboard_page.page = login_page.page
    # assert dashboard_page.is_loaded()

@then(parsers.parse('I should see an error message "{error_message}"'))
def verify_login_error(login_page, error_message):
    pass
    # selector = "div.alert"
    # login_page.page.wait_for_selector(selector)
    # content = login_page.page.inner_text(selector)
    # assert error_message.lower() in content.lower()