"""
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

