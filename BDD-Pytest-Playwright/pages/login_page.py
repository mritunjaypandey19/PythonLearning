from pages.base_page import BasePage

class LoginPage(BasePage):
    email_input = 'input[name="Email"]'
    password_input = 'input[name="Password"]'
    submit_button = 'button[class="button-1 login-button"]'

    def go_to_login_page(self):
        self.page.goto("https://demo.nopcommerce.com/login")

    def login(self, username: str, password: str):
        self.page.fill(self.email_input, username)
        self.page.fill(self.password_input, password)
        self.page.click(self.submit_button)