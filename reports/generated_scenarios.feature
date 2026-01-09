Feature: User Management System
  Testing user authentication and management features

  Scenario: Successful login with valid credentials
    Given the user is on the login page
    When the user enters valid username "admin" and password "admin123"
    And the user clicks the login button
    Then the user should be logged in successfully
    And the dashboard should be displayed

  Scenario: User registration with new credentials
    Given the user is logged in
    When the user enters new username "newuser", email "new@example.com", and password "newpass123"
    And the user submits the registration form
    Then the user should be registered successfully
    And a success message should be displayed

  Scenario: Approve pending request
    Given the user is logged in
    And there is a pending request with ID "REQ001"
    When the user enters request ID "REQ001"
    And the user clicks the approve button
    Then the request should be approved
    And a success message should be displayed

  Scenario: Login fails with invalid credentials
    Given the user is on the login page
    When the user enters invalid username "wronguser" and password "wrongpass"
    And the user clicks the login button
    Then an error message should be displayed
    And the user should not be logged in

  Scenario: Registration fails with existing username
    Given the user is logged in
    And a user with username "admin" already exists
    When the user tries to register with username "admin"
    And the user submits the registration form
    Then an error message indicating username exists should be displayed
    And the user should not be registered

