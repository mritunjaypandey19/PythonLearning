# 1. Flight Search – One Way Journey

Feature: Flight Search

Scenario: Search for a one-way flight
    Given the user is on the MakeMyTrip homepage
    And the user selects "Flights" as the booking option
    And the user selects "One Way" trip type
    When the user enters "Delhi" as the source city
    And the user enters "Mumbai" as the destination city
    And the user selects a travel date
    And the user clicks on "Search"
    Then the list of available flights between Delhi and Mumbai should be displayed

# 2. Round Trip Booking
# gherkin
# Copy code
# Feature: Round Trip Flight Booking

#   Scenario: Search for a round-trip flight
#     Given the user is on the MakeMyTrip flight search page
#     And the user selects "Round Trip"
#     When the user enters valid source and destination cities
#     And the user selects departure and return dates
#     And the user clicks on the search button
#     Then round trip flight options should be displayed for the selected dates
# 3. Hotel Search
# gherkin
# Copy code
# Feature: Hotel Search

#   Scenario: Search for hotels in a specific city
#     Given the user is on the MakeMyTrip Hotels page
#     When the user enters "Goa" as the city
#     And selects check-in and check-out dates
#     And selects "2 Adults" as guest details
#     And clicks on the "Search" button
#     Then a list of available hotels in Goa should be displayed

# 4. User Login With OTP

# Feature: Login via Mobile OTP

# Scenario: Successful login using OTP
#     Given the user is on the MakeMyTrip login page
#     When the user enters a valid mobile number
#     And requests an OTP
#     And enters the correct OTP
#     Then the user should be successfully logged in

# #5. Invalid Login Attempt

# Feature: Invalid Login Handling

  
# Scenario: Login fails due to incorrect OTP
#     Given the user has requested an OTP for login
#     When the user enters an incorrect OTP
#     Then an error message "Incorrect OTP" should be displayed
#     And the user should remain on the login screen

# #6. Apply Filters on Flight Search

# Feature: Filter Flight Results

#   Scenario: Apply non-stop filter on flight search results
#     Given the user has performed a flight search
#     When the user applies the "Non-Stop" filter
#     Then only nonstop flights should be displayed in results

# # 7. Booking a Flight

# Feature: Flight Booking

#   Scenario: Complete booking flow for a flight
#     Given the user has selected a flight from the search results
#     When the user enters traveler details
#     And selects any add-ons like insurance or seat selection
#     And completes the payment
#     Then a booking confirmation page should be displayed