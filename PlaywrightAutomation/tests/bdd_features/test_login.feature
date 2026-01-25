Feature: Login Functionality
  As a user
  I want to log in to the application
  So that I can access my account

  Scenario: Successful login with valid credentials
    Given I am on the login page
    When I log in with username "testuser" and password "password123"
    Then I should see the dashboard page

  Scenario: Unsuccessful login with invalid credentials
    Given I am on the login page
    When I log in with username "invaliduser" and password "wrongpassword"
    Then I should see an error message "Invalid username or password"
