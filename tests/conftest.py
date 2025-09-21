import os

import pytest

import settings
from services import create_service_factory

pytest_plugins = [
    "fixtures.browser_fixtures",
    "fixtures.allure_fixtures",
]


@pytest.fixture
def service_factory(get_browser_page):
    """Фикстура предоставляет фабрику сервисов для тестов."""
    factory = create_service_factory(get_browser_page)
    yield factory
    factory.clear_cache()


def pytest_addoption(parser) -> None:
    parser.addoption("--url", action="store", default=None, help="Custom URL")
    parser.addoption(
        "--stand",
        action="store",
        choices=["corp-develop", "corp-master", "irao-develop", "irao-master"],
        default=None,
        help="Choose platform stand: corp or irao, develop or master",
    )
    parser.addoption("--users", action="store", default=None)
    # parser.addoption("--browser", action="store", default=None) # встроено в pytest-playwright
    parser.addoption("--headless", action="store", default=None)
    parser.addoption("--timeout", action="store", default=None)


def pytest_configure(config) -> None:
    stand = config.getoption("stand") or os.getenv("SELECTED_STAND")
    custom_url = config.getoption("url") or os.getenv("CUSTOM_URL")
    if custom_url:
        settings.CUSTOM_URL = custom_url
    elif stand == "develop":
        settings.BASE_CORP_URL = settings.DEVELOP_CORP_URL
        settings.BASE_AUTH_ELK_CORP_URL = settings.DEVELOP_AUTH_BY_ELK_TO_CORP_URL
        settings.BASE_AUTH_BO_CORP_URL = settings.DEVELOP_AUTH_BY_BO_TO_CORP_URL
    elif stand == "master":
        settings.BASE_CORP_URL = settings.MASTER_CORP_URL
        settings.BASE_AUTH_ELK_CORP_URL = settings.MASTER_AUTH_BY_ELK_TO_CORP_URL
        settings.BASE_AUTH_BO_CORP_URL = settings.MASTER_AUTH_BY_BO_TO_CORP_URL

    settings.BROWSER_TYPE = config.getoption("browser") or settings.BROWSER_TYPE
    settings.IS_HEADLESS = config.getoption("headless") or settings.IS_HEADLESS
    settings.TIMEOUT = config.getoption("timeout") or settings.TIMEOUT

    # Вывод конфигурации в консоль
    print("\n========================== Test Configuration =================================")
    print(f"Stand URL: {settings.BASE_CORP_URL}")
    print(f"ELK URL: {settings.BASE_AUTH_ELK_CORP_URL}")
    print(f"Back Office URL: {settings.BASE_AUTH_BO_CORP_URL}")
    print(f"Browser: {settings.BROWSER_TYPE}")
    print(f"Headless: {settings.IS_HEADLESS}")
    print(f"Timeout: {settings.TIMEOUT}ms")
    print("===============================================================================\n")
