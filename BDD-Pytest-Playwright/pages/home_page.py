from pages.base_page import BasePage

class HomePage(BasePage):

    FLIGHTS_TAB = "//span[text()='Flights']"
    ONE_WAY_TRIP = "//li[contains(@data-cy,'oneWayTrip')]"

    def open(self):
        self.page.goto("https://www.makemytrip.com/")
        self.page.wait_for_timeout(3000)  # handle popups

    def select_flights_tab(self):
        self.click(self.FLIGHTS_TAB)

    def select_one_way_trip(self):
        self.click(self.ONE_WAY_TRIP)
