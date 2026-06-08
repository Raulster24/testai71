import pytest

from config.settings import settings
from utils.logger import get_logger

log = get_logger("framework")


@pytest.fixture
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "base_url": settings.base_url,
        "viewport": {"width": settings.viewport_width, "height": settings.viewport_height},
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {**browser_type_launch_args, "headless": settings.headless, "slow_mo": settings.slow_mo}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        log.error("FAILED %s (artifacts under reports/artifacts)", item.nodeid)
