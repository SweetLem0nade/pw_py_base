import settings

pytest_plugins = [
    'fixtures.page_fixtures',
    'fixtures.allure_fixtures',
]


def pytest_addoption(parser) -> None:
    parser.addoption(
        '--url',
        action='store',
        default=None
    )
    parser.addoption(
        '--users',
        action='store',
        default=None
    )
    parser.addoption(
        '--browser',
        action='store',
        default=None
    )
    parser.addoption(
        '--headless',
        action='store',
        default=None
    )
    parser.addoption(
        '--timeout',
        action='store',
        default=None
    )


def pytest_configure(config) -> None:
    settings.BASE_CORP_URL = config.getoption("url") or settings.BASE_CORP_URL
    settings.USERS = config.getoption("users") or settings.USERS
    settings.BROWSER_TYPE = config.getoption("browser") or settings.BROWSER_TYPE
    settings.IS_HEADLESS = config.getoption("headless") or settings.IS_HEADLESS
    settings.TIMEOUT = config.getoption("timeout") or settings.TIMEOUT
