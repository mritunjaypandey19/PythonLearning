from pytest_bdd import scenarios, given, when, then
from pages.home_page import HomePage
from pages.flight_search_page import FlightSearchPage

scenarios('../bdd_features/test_makeMytrip.feature')

@given("the user is on the MakeMyTrip homepage")
def open_homepage(page, context):
    context["home"] = HomePage(page)
    context["flight"] = FlightSearchPage(page)
    context["home"].open()


@given('the user selects "Flights" as the booking option')
def select_flights(context):
    context["home"].select_flights_tab()


@given('the user selects "One Way" trip type')
def select_one_way(context):
    context["home"].select_one_way_trip()


@when('the user enters "Delhi" as the source city')
def enter_source_city(context):
    context["flight"].enter_source_city("Delhi")


@when('the user enters "Mumbai" as the destination city')
def enter_destination_city(context):
    context["flight"].enter_destination_city("Mumbai")


@when("the user selects a travel date")
def select_date(context):
    context["flight"].select_travel_date()


@when('the user clicks on "Search"')
def click_search(context):
    context["flight"].click_search()


@then("the list of available flights between Delhi and Mumbai should be displayed")
def verify_results(context):
    assert context["flight"].verify_flights_loaded(), "Flight results NOT displayed!"
