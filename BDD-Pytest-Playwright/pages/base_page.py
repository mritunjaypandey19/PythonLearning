class BasePage:
    def __init__(self, page):
        self.page = page

    def click(self, locator):
        self.page.click(locator)

    def fill(self, locator, text):
        self.page.fill(locator, text)

    def wait_for(self, locator, timeout=10000):
        self.page.wait_for_selector(locator, timeout=timeout)
