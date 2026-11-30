import pytest
from utils.driver_factory import get_driver
from datetime import datetime
from pathlib import Path
 
 
@pytest.fixture
def driver():
 
    driver = get_driver()
 
    yield driver
 
    driver.quit()
 
 
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
 
    outcome = yield
    report = outcome.get_result()
 
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)
            screenshot = screenshots_dir / f"{item.name}_{fecha}.png"
            driver.save_screenshot(str(screenshot))
    