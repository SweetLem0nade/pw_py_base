import glamor as allure
from _pytest.fixtures import fixture
from playwright.sync_api import sync_playwright

import settings
from help import helper
from pages.base_page import BasePage


@fixture(scope='session')
@allure.title.setup('Получение экземпляра Playwright')
@allure.title.teardown('Закрытие экземпляра Playwright')
def get_playwright():
    with sync_playwright() as playwright:
        yield playwright


@fixture(scope='session', params=[settings.BROWSER_TYPE], ids=[settings.BROWSER_TYPE])
@allure.title.setup('Получение экземпляра браузера')
@allure.title.teardown('Закрытие экземпляра браузера')
def get_browser(get_playwright, request):
    """params and ids possible params: ['chromium', 'firefox', 'webkit']"""
    browser = request.param
    # save browser type to env variable so fixtures and tests can get current browser
    # Needed to skip unused browser-test combinations
    headless = request.config.getini('headless')
    if headless == 'True':
        headless = True
    else:
        headless = False

    if browser == 'chromium':
        bro = get_playwright.chromium.launch(headless=headless)
    elif browser == 'firefox':
        bro = get_playwright.firefox.launch(headless=headless)
    elif browser == 'webkit':
        bro = get_playwright.webkit.launch(headless=headless)
    else:
        assert False, 'Unsupported browser type'

    yield bro
    bro.close()


@fixture(scope='function')
@allure.title.setup('Получение экземпляра страницы и запуск trace')
@allure.title.teardown('Закрытие экземпляра страницы')
def page_no_auth(get_browser, request):
    base_url = request.config.getini('base_url')
    app = BasePage(get_browser, base_url=base_url, **settings.BROWSER_OPTIONS)
    app.context.tracing.start(screenshots=True, snapshots=True, sources=True)
    app.go_to_url('/')
    yield app
    app.close_page_and_context()


@fixture(scope='function')
@allure.title.setup('Авторизация заказчиком')
@allure.title.teardown('Завершение авторизации заказчиком')
def page_customer(page_no_auth, request):
    """page for customer authorization"""
    users = request.config.getoption('--users')
    config = helper.load_config(request.session.fspath.strpath, users)
    app = page_no_auth
    role = request.param
    app.auth_by_login_password(**config['users'][role])
    yield app


@fixture(scope='function')
@allure.title.setup('Авторизация поставщиком')
@allure.title.teardown('Завершение авторизации поставщиком')
def page_supplier(page_no_auth, request):
    """page for supplier authorization"""
    users = request.config.getoption('--users')
    config = helper.load_config(request.session.fspath.strpath, users)
    app = page_no_auth
    role = request.param
    app.auth_by_login_password(**config['users'][role])
    yield app


@fixture(scope='function')
@allure.title.setup('Авторизация оператором')
@allure.title.teardown('Завершение авторизации оператором')
def page_operator(page_no_auth, request):
    """page for operator authorization"""
    users = request.config.getoption('--users')
    config = helper.load_config(request.session.fspath.strpath, users)
    app = page_no_auth
    role = request.param
    app.auth_by_login_password(**config['users'][role])
    yield app


@fixture(scope='function')
@allure.title.setup('Авторизация администратором')
@allure.title.teardown('Завершение авторизации администратором')
def page_admin(page_no_auth, request):
    """page for admin authorization"""
    users = request.config.getoption('--users')
    config = helper.load_config(request.session.fspath.strpath, users)
    app = page_no_auth
    role = request.param
    app.auth_by_login_password(**config['users'][role])
    yield app
