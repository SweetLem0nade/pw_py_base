import json
import os.path
import platform
import time
from os import path
from os.path import dirname, join
from typing import Any, Callable, Optional

import allure
from _pytest.fixtures import SubRequest
from from_root import from_root
from playwright.sync_api import sync_playwright
from pytest import fixture, hookimpl

from helpers.web_service import WebService
from pages.application import App
from settings import *


# @fixture(autouse=True, scope='session')
# def condition(request):
#     logging.info('preconditions started')
#     base_url = request.config.getini('base_url')
#     secure = request.config.getini('secure')
#     config = load_config(secure)
#     yield
#     logging.info('postconditions started')
#     web = WebService(base_url)
#     web.login(**config['users']['userRole3'])
#     for test in request.node.items:
#         if len(test.own_markers) > 0:
#             if test.own_markers[0].name == 'test_id':
#                 if test.result_call.passed:
#                     web.report_test(test.own_markers[0].args[0], 'PASS')
#                 if test.result_call.failed:
#                     web.report_test(test.own_markers[0].args[0], 'FAIL')


@fixture(scope='session')
def get_web_service(request):
    base_url = request.config.getini('base_url')
    secure = request.config.getini('secure')
    config = load_config(secure)
    web = WebService(base_url)
    web.login(**config['users']['customer'])
    yield web
    web.close()


# @fixture(scope='session')
# def get_db(request):
#     path = request.config.getini('db_path')
#     db = DataBase(path)
#     yield db
#     db.close()


@fixture(scope='session')
def get_playwright():
    with sync_playwright() as playwright:
        yield playwright


@fixture(scope='session', params=['chromium'], ids=['chromium'])
def get_browser(get_playwright, request):
    """
    @fixture params and ids possible params:
    ['chromium', 'firefox', 'webkit']
    """
    browser = request.param
    headless = request.config.getini('headless')
    # os.environ['PWBROWSER'] = browser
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
        assert False, 'unsupported browser type'

    yield bro
    bro.close()
    # del os.environ['PWBROWSER']


@fixture(scope='session')
def desktop_app(get_browser, request):
    base_url = request.config.getini('base_url')
    app = App(get_browser, base_url=base_url, **BROWSER_OPTIONS)
    app.goto('/')
    yield app
    app.close()


# @fixture(scope='function', params=['CUSTOMERS', 'SUPPLIERS', 'OPERATORS'])
# def user_role(request):
#     user = request.param
#     yield user


@fixture(scope='session', params=['customer1', 'customer2', 'supplier1', 'supplier2', 'supplier3', 'admin', 'operator'])
def desktop_app_auth(desktop_app, request):
    secure = request.config.getini('secure')
    config = load_config(secure)
    app = desktop_app
    # print(f"\n[Авторизован под ролью]: {user_role}\n[Пользователь]: {request.param}\n")
    role = request.param
    print(f"\n[Авторизован под пользователем]: {role}\n")
    app.login(**config['users'][role])
    app = desktop_app
    yield app


@fixture(scope='session', params=['customer', 'customer2', 'supplier', 'admin', 'operator'])
def desktop_app_auth_logout(desktop_app, request):
    secure = request.config.getini('secure')
    config = load_config(secure)
    app = desktop_app
    role = request.param
    app.login(**config['users'][role])
    app.logout()
    yield app


@fixture(scope='session')
def desktop_app_bob(get_browser, request):
    base_url = request.config.getini('base_url')
    secure = request.config.getini('secure')
    config = load_config(secure)
    app = App(get_browser, base_url=base_url, **BROWSER_OPTIONS)
    app.login(**config['users']['supplier'])
    yield app
    app.close()


@fixture(scope='session', params=['iPhone 13', 'Pixel 5'])
def mobile_app(get_playwright, get_browser, request):
    base_url = request.config.getini('base_url')
    device = request.param
    device_config = get_playwright.devices.get(device)
    if device_config is not None:
        device_config.update(BROWSER_OPTIONS)
    else:
        device_config = BROWSER_OPTIONS
    app = App(get_browser, base_url=base_url, **device_config)
    app.goto('/')
    yield app
    app.close()


@fixture(scope='session')
def mobile_app_auth(mobile_app, request):
    # if os.environ.get('PWBROWSER') == 'firefox':
    #     pytest.skip()
    secure = request.config.getini('secure')
    config = load_config(secure)
    app = mobile_app
    app.goto('/login')
    # app.login(**settings.USER)
    app.login(**config['users']['customer'])
    yield app


def pytest_addoption(parser):
    parser.addini('base_url', help='master-corp', default='https://platform223-master-corp.roseltorg.tech')
    parser.addini('login_url', help='master-corp', default='https://platform223-master-corp.roseltorg.tech/login')
    parser.addini('secure', help='users list', default='secure.json')
    parser.addini('device', help='test environment', default='')
    parser.addini('browser', help='browser for test run', default='chromium')
    parser.addini('headless', help='run browser in headless mode', default='True')
    parser.addini('db_path', help='path to sqlite db file', default='C:\\test\\TestMe-TCM\\db.sqlite3')


def load_config(file):
    config_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), file)
    with open(config_file) as cfg:
        return json.loads(cfg.read())


def parse_json(file):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), file), 'r') as f:
        try:
            data = json.load(f)
        except json.decoder.JSONDecodeError as e:
            print(f'Error decoding JSON: {e}')
    return data


# ALLURE

@hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()
    # result.when == "setup" >> "call" >> "teardown"
    setattr(item, f'result_{result.when}', result)


@fixture(scope='function', autouse=True)
def make_screenshots(request):
    yield
    if request.node.result_call.failed:
        for arg in request.node.funcargs.values():
            if isinstance(arg, App):
                allure.attach(body=arg.page.screenshot(),
                              name='screenshot',
                              attachment_type=allure.attachment_type.PNG)
                project_root = dirname(dirname(__file__))
                path = join(project_root, 'reports' + os.sep + 'trace.zip')
                while not os.path.exists(path):
                    time.sleep(1)
                if os.path.isfile(path):
                    allure.attach.file(
                        source=path,
                        name='trace',
                        attachment_type=allure.attachment_type.ZIP)
                else:
                    raise ValueError("%s isn't a file!" % path)


ALLURE_ENVIRONMENT_PROPERTIES_FILE = 'environment.properties'
ALLUREDIR_OPTION = '--alluredir'


@fixture(scope='session', autouse=True)
def add_allure_environment_property(request: SubRequest) -> Optional[Callable]:
    environment_properties = dict()

    def maker(key: str, value: Any):
        environment_properties.update({key: value})

    yield maker
    alluredir = request.config.getoption(ALLUREDIR_OPTION)
    if not alluredir or not path.isdir(alluredir) or not environment_properties:
        return
    allure_env_path = path.join(alluredir, ALLURE_ENVIRONMENT_PROPERTIES_FILE)
    with open(allure_env_path, 'w') as _f:
        data = '\n'.join([f'{variable}={value}' for variable, value in environment_properties.items()])
        _f.write(data)


@fixture(autouse=True)
def cenpprop(add_allure_environment_property: Callable, request) -> None:
    add_allure_environment_property('PLATFORM', platform.platform())
    add_allure_environment_property('PYTHON_VERSION', platform.python_version())
    add_allure_environment_property('BROWSER', request.config.getini('browser'))
    add_allure_environment_property('HEADLESS', request.config.getini('headless'))
    add_allure_environment_property('BASE_URL', request.config.getini('base_url'))
