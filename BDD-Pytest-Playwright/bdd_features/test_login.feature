Feature: Login functionality

  Scenario: Successful login
    Given I am on the login page
    When I log in with username "jay.mritunjayp@gmail.com" and password "Test@12345"
    Then I should see the dashboard

  Scenario: Failed login
    Given I am on the login page
    When I log in with username "wrong.user@gmail.com" and password "wrongpass"
    Then I should see an error message "Invalid credentials"