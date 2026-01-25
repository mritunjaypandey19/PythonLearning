import os
import sys
import pytest
import sys
from pathlib import Path

# Add the project root to Python path
sys.path.insert(0, str(Path(__file__).parent))
# ensure local project folder and its parent are on sys.path so local packages like 'apis' can be imported
current_dir = os.path.abspath(os.path.dirname(__file__))
workspace_root = os.path.abspath(os.path.join(current_dir, ".."))
# insert current_dir and workspace_root to sys.path if not already present
for _path in (current_dir, workspace_root):
    if _path not in sys.path:
        sys.path.insert(0, _path)
try:
    from utilities.logger import get_logger
    from utilities.config_reader import read_config
except ImportError as e:
    print(f"Failed to import from utilities. sys.path: {sys.path}")
    print(f"Error details: {e}")
    raise

try:
    from apis.user_api import UsersAPI
except ImportError as e:
    print(f"Failed to import 'apis.user_api'. sys.path: {sys.path}")
    print("Ensure the 'apis' package exists in the project directory (and add __init__.py if required).")
    print(f"Error details: {e}")
    raise


@pytest.fixture(scope="session")
def api_client():
    return UsersAPI()

@pytest.fixture(scope="session")
def logger():
    return get_logger("pytest_framework")

@pytest.fixture(scope="session")
def app_config():
    return read_config()["ui"]

# Playwright browser setup
@pytest.fixture
def browser_context(playwright, app_config):
    browser = getattr(playwright, app_config["browser"]).launch(headless=False)
    context = browser.new_context()
    yield context
    context.close()
    browser.close()

@pytest.fixture
def page(browser_context, app_config):
    page = browser_context.new_page()
    page.goto(app_config["app_url"])
    yield page
    page.close()
