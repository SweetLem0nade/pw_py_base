# [ FIXTURES DIR ]

import settings

pytest_plugins = [
    'fixtures.page_fixtures',
    'fixtures.allure_fixtures'
]


def pytest_addoption(parser):
    parser.addoption('--users', action='store', default=settings.USERS)
    parser.addini('base_url', help='project url', default=settings.APP_URL)
    parser.addini('browser', help='browser for test run', default=settings.BROWSER_TYPE)
    parser.addini('headless', help='run browser in headless mode', default=settings.IS_HEADLESS)
