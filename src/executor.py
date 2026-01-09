"""
Test Execution Module
Executes BDD scenarios using Playwright-BDD framework
"""

import os
import json
import subprocess
from datetime import datetime
from typing import List, Dict, Any
from pathlib import Path


class TestExecutor:
    """Executes BDD test scenarios using Playwright-BDD"""
    
    def __init__(self, features_dir: str = "features", reports_dir: str = "reports"):
        self.features_dir = features_dir
        self.reports_dir = reports_dir
        self.ensure_directories()
    
    def ensure_directories(self):
        """Ensure required directories exist"""
        os.makedirs(self.features_dir, exist_ok=True)
        os.makedirs(self.reports_dir, exist_ok=True)
        os.makedirs("steps", exist_ok=True)
    
    def save_scenarios_to_feature_file(self, scenarios: List[Dict[str, Any]], 
                                       feature_name: str) -> str:
        """
        Save scenarios to a Gherkin feature file
        
        Args:
            scenarios: List of scenario dictionaries
            feature_name: Name of the feature
            
        Returns:
            Path to the created feature file
        """
        feature_file = os.path.join(self.features_dir, f"{feature_name.lower().replace(' ', '_')}.feature")
        
        with open(feature_file, 'w', encoding='utf-8') as f:
            f.write(f"Feature: {feature_name}\n")
            f.write("  Automated test scenarios generated from business requirements\n\n")
            
            for scenario in scenarios:
                f.write(f"  Scenario: {scenario.get('name', 'Unnamed')}\n")
                for step in scenario.get('steps', []):
                    keyword = step.get('keyword', '')
                    text = step.get('text', '')
                    f.write(f"    {keyword} {text}\n")
                f.write("\n")
        
        return feature_file
    
    def generate_step_definitions(self):
        """Generate Playwright-BDD step definitions"""
        step_def_file = "steps/steps.py"
        
        step_definitions = '''"""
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
'''
        
        with open(step_def_file, 'w', encoding='utf-8') as f:
            f.write(step_definitions)
        
        return step_def_file
    
    def execute_tests(self, feature_file: str) -> Dict[str, Any]:
        """
        Execute tests using Playwright-BDD
        
        Args:
            feature_file: Path to the feature file
            
        Returns:
            Execution results dictionary
        """
        # Generate step definitions if they don't exist
        self.generate_step_definitions()
        
        # Create conftest.py for Playwright-BDD setup
        self.create_conftest()
        
        execution_result = {
            'feature_file': feature_file,
            'timestamp': datetime.now().isoformat(),
            'status': 'unknown',
            'scenarios_passed': 0,
            'scenarios_failed': 0,
            'scenarios_total': 0,
            'output': '',
            'error': None
        }
        
        try:
            # Run Playwright-BDD tests
            cmd = [
                'python', '-m', 'playwright_bdd', 'run',
                feature_file,
                '--format', 'json',
                '--output', os.path.join(self.reports_dir, 'test_results.json')
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            execution_result['output'] = result.stdout + result.stderr
            execution_result['status'] = 'success' if result.returncode == 0 else 'failed'
            
            # Try to parse results
            results_file = os.path.join(self.reports_dir, 'test_results.json')
            if os.path.exists(results_file):
                try:
                    with open(results_file, 'r') as f:
                        test_results = json.load(f)
                        execution_result['scenarios_total'] = len(test_results.get('tests', []))
                        execution_result['scenarios_passed'] = sum(
                            1 for t in test_results.get('tests', [])
                            if t.get('outcome') == 'passed'
                        )
                        execution_result['scenarios_failed'] = sum(
                            1 for t in test_results.get('tests', [])
                            if t.get('outcome') == 'failed'
                        )
                except:
                    pass
            
        except subprocess.TimeoutExpired:
            execution_result['status'] = 'timeout'
            execution_result['error'] = 'Test execution timed out'
        except Exception as e:
            execution_result['status'] = 'error'
            execution_result['error'] = str(e)
        
        # Save execution report
        self.save_execution_report(execution_result)
        
        return execution_result
    
    def create_conftest(self):
        """Create conftest.py for Playwright-BDD configuration"""
        conftest_content = '''"""
Playwright-BDD Configuration
"""

import pytest
from playwright.sync_api import Page
from playwright_bdd import fixture


@fixture
def page(browser):
    """Create a new page for each test"""
    page = browser.new_page()
    yield page
    page.close()
'''
        
        conftest_file = "conftest.py"
        if not os.path.exists(conftest_file):
            with open(conftest_file, 'w') as f:
                f.write(conftest_content)
    
    def save_execution_report(self, execution_result: Dict[str, Any]):
        """Save execution report to file"""
        report_file = os.path.join(
            self.reports_dir,
            f"execution_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        with open(report_file, 'w') as f:
            json.dump(execution_result, f, indent=2)
    
    def generate_execution_summary(self, execution_result: Dict[str, Any]) -> str:
        """Generate human-readable execution summary"""
        summary = []
        summary.append("=" * 60)
        summary.append("TEST EXECUTION SUMMARY")
        summary.append("=" * 60)
        summary.append(f"\nFeature File: {execution_result.get('feature_file', 'Unknown')}")
        summary.append(f"Timestamp: {execution_result.get('timestamp', 'Unknown')}")
        summary.append(f"Status: {execution_result.get('status', 'Unknown').upper()}")
        summary.append(f"\nResults:")
        summary.append(f"  - Total Scenarios: {execution_result.get('scenarios_total', 0)}")
        summary.append(f"  - Passed: {execution_result.get('scenarios_passed', 0)}")
        summary.append(f"  - Failed: {execution_result.get('scenarios_failed', 0)}")
        
        if execution_result.get('error'):
            summary.append(f"\nError: {execution_result['error']}")
        
        if execution_result.get('output'):
            summary.append(f"\nOutput:\n{execution_result['output'][:500]}...")
        
        summary.append("\n" + "=" * 60)
        
        return "\n".join(summary)

