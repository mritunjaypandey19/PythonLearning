class BasePage:
    """Class representing a base page"""
    def __init__(self, page):
        self.page = page

    async def goto(self, url):
        """Function to navigate to a specific URL."""
        await self.page.goto(url)