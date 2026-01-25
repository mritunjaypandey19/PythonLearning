from pages.base_page import BasePage

class FlightSearchPage(BasePage):

    FROM_CITY = "//label[@for='fromCity']"
    FROM_INPUT = "//input[@placeholder='From']"

    TO_CITY = "//label[@for='toCity']"
    TO_INPUT = "//input[@placeholder='To']"

    DEPARTURE = "//label[@for='departure']"

    SEARCH_BTN = "//a[contains(text(),'Search')]"

    FLIGHT_RESULTS = "//div[contains(@class,'listingCard')]"

    def enter_source_city(self, city):
        self.click(self.FROM_CITY)
        self.fill(self.FROM_INPUT, city)
        self.click(f"//p[contains(text(), '{city}')]")

    def enter_destination_city(self, city):
        self.click(self.TO_CITY)
        self.fill(self.TO_INPUT, city)
        self.click(f"//p[contains(text(), '{city}')]")

    def select_travel_date(self):
        self.click(self.DEPARTURE)
        # Select the first available date
        self.click("(//div[contains(@class,'DayPicker-Day') and not(contains(@class,'disabled'))])[1]")

    def click_search(self):
        self.click(self.SEARCH_BTN)

    def verify_flights_loaded(self):
        self.wait_for(self.FLIGHT_RESULTS, timeout=15000)
        results = self.page.query_selector_all(self.FLIGHT_RESULTS)
        return len(results) > 0
