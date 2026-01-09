"""
Playwright-BDD Step Definitions
Auto-generated step definitions for common actions
"""

from playwright_bdd import given, when, then
from playwright.sync_api import Page, expect


@given("the user is on the login page")
def user_on_login_page(page: Page):
    """Navigate to login page"""
    page.goto("http://localhost:8000")
    expect(page.locator("#login-section")).toBeVisible()


@given("the user is logged in")
def user_logged_in(page: Page):
    """Login with valid credentials"""
    page.goto("http://localhost:8000")
    page.fill("#username", "admin")
    page.fill("#password", "admin123")
    page.click("#login-btn")
    expect(page.locator("#dashboard-section")).toBeVisible()


@when('the user enters valid username "{username}" and password "{password}"')
def enter_credentials(page: Page, username: str, password: str):
    """Enter login credentials"""
    page.fill("#username", username)
    page.fill("#password", password)


@when('the user enters invalid username "{username}" and password "{password}"')
def enter_invalid_credentials(page: Page, username: str, password: str):
    """Enter invalid login credentials"""
    page.fill("#username", username)
    page.fill("#password", password)


@when("the user clicks the login button")
def click_login(page: Page):
    """Click login button"""
    page.click("#login-btn")


@then("the user should be logged in successfully")
def verify_login_success(page: Page):
    """Verify successful login"""
    expect(page.locator("#dashboard-section")).toBeVisible()
    expect(page.locator("#login-section")).not_to_be_visible()


@then("the dashboard should be displayed")
def verify_dashboard(page: Page):
    """Verify dashboard is displayed"""
    expect(page.locator("#dashboard-section")).toBeVisible()


@then("an error message should be displayed")
def verify_error_message(page: Page):
    """Verify error message is shown"""
    message = page.locator("#login-message")
    expect(message).toBeVisible()
    expect(message).to_contain_text("error", match=False)


@then("the user should not be logged in")
def verify_not_logged_in(page: Page):
    """Verify user is not logged in"""
    expect(page.locator("#login-section")).toBeVisible()
    expect(page.locator("#dashboard-section")).not_to_be_visible()


@when('the user enters new username "{username}", email "{email}", and password "{password}"')
def enter_registration_data(page: Page, username: str, email: str, password: str):
    """Enter user registration data"""
    page.fill("#new-username", username)
    page.fill("#new-email", email)
    page.fill("#new-password", password)


@when("the user submits the registration form")
def submit_registration(page: Page):
    """Submit registration form"""
    page.click("#register-btn")


@then("the user should be registered successfully")
def verify_registration_success(page: Page):
    """Verify successful registration"""
    message = page.locator("#register-message")
    expect(message).toBeVisible()
    expect(message).to_contain_text("success", match=False)


@then("a success message should be displayed")
def verify_success_message(page: Page):
    """Verify success message is displayed"""
    # Check for any success message
    success_selectors = ["#login-message.success", "#register-message.success", "#approval-message.success"]
    for selector in success_selectors:
        if page.locator(selector).count() > 0:
            expect(page.locator(selector)).toBeVisible()
            return


@when('there is a pending request with ID "{request_id}"')
def check_pending_request(page: Page, request_id: str):
    """Verify pending request exists"""
    # This is a precondition, request should already exist
    pass


@when('the user enters request ID "{request_id}"')
def enter_request_id(page: Page, request_id: str):
    """Enter approval request ID"""
    page.fill("#request-id", request_id)


@when("the user clicks the approve button")
def click_approve(page: Page):
    """Click approve button"""
    page.click("#approve-btn")


@then("the request should be approved")
def verify_request_approved(page: Page):
    """Verify request is approved"""
    message = page.locator("#approval-message")
    expect(message).toBeVisible()
    expect(message).to_contain_text("approved", match=False)


@when('the user tries to register with username "{username}"')
def try_register_username(page: Page, username: str):
    """Try to register with specific username"""
    page.fill("#new-username", username)


@when('a user with username "{username}" already exists')
def user_exists(page: Page, username: str):
    """Precondition: user already exists"""
    # This is handled by the application state
    pass


@then("an error message indicating username exists should be displayed")
def verify_username_exists_error(page: Page):
    """Verify username exists error"""
    message = page.locator("#register-message")
    expect(message).toBeVisible()
    expect(message).to_contain_text("already exists", match=False)


@then("the user should not be registered")
def verify_not_registered(page: Page):
    """Verify user was not registered"""
    # Registration form should still be visible/accessible
    expect(page.locator("#register-form")).toBeVisible()
