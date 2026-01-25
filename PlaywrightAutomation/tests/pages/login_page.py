from .base_page import BasePage

class LoginPage(BasePage):
    """Class representing the login page"""
    USERNAME_INPUT = 'input[name="username"]'
    PASSWORD_INPUT = 'input[name="password"]'
    LOGIN_BUTTON = 'button[type="submit"]'
    DASHBOARD_HEADER = 'h1.dashboard-title'
    
    async def login(self, username, password):
        """Log in to the application."""
        await self.page.fill(self.USERNAME_INPUT, username)
        await self.page.fill(self.PASSWORD_INPUT, password)
        await self.page.click(self.LOGIN_BUTTON)
  
    async def is_dashboard_visible(self):
        """Check if the dashboard page is visible after login."""
        return await self.page.is_visible(self.DASHBOARD_HEADER)