import json
import os.path
import platform
from os import path
from typing import Any, Callable, Optional

import allure
from _pytest.fixtures import SubRequest
from playwright.sync_api import sync_playwright
from pytest import fixture, hookimpl

from pages.application import App
from settings import *


# @fixture(autouse=True, scope='session')
# def preconditions(request):
#     """
#     Global fixtures.
#     Run automatically before all tests and executes part before yield statement as test precondition.
#     Executes code after yield statement after last test executed as test post conditions
#     :param request: pytest fixture
#     https://docs.pytest.org/en/6.2.x/reference.html#std-fixture-request
#     """
#     logging.info('[preconditions started]')
#     yield
#     logging.info('[postconditions started]')

@fixture(scope='session')
def get_playwright():
    """returns single instance of playwright itself"""
    with sync_playwright() as playwright:
        yield playwright


@fixture(scope='session', params=['chromium'], ids=['chromium'])
def get_browser(get_playwright, request):
    """params and ids possible params: ['chromium', 'firefox', 'webkit']"""
    browser = request.param
    # save browser type to env variable so fixtures and tests can get current browser
    # Needed to skip unused browser-test combinations
    os.environ['PWBROWSER'] = browser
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
    del os.environ['PWBROWSER']


@fixture(scope='session')
def get_app_without_auth(get_browser, request):
    """fixture of playwright for unauthorized tests"""
    base_url = request.config.getini('base_url')
    app = App(get_browser, base_url=base_url, **BROWSER_OPTIONS)
    app.context.tracing.start(screenshots=True, snapshots=True, sources=True)
    app.go_to_url('/')
    yield app
    app.close()


@fixture(scope='session')
def get_app_with_auth(get_app_without_auth, request):
    """fixture of playwright for authorized tests"""
    users = request.config.getoption('--users')
    config = load_config(request.session.fspath.strpath, users)
    app = get_app_without_auth
    role = request.param
    app.auth_by_login_password(**config['users'][role])
    # print(f'\n[Авторизован под пользователем]: {role}\n')
    yield app


def pytest_addoption(parser):
    parser.addoption('--users', action='store', default='users.json')
    parser.addini('base_url', help='master-corp', default='https://platform223-master-corp.roseltorg.tech')
    parser.addini('login_url', help='master-corp', default='https://platform223-master-corp.roseltorg.tech/login')
    parser.addini('device', help='test environment', default='')
    parser.addini('browser', help='browser for test run', default='chromium')
    parser.addini('headless', help='run browser in headless mode', default='False')


def load_config(project_path: str, file: str) -> dict:
    """request.session.fspath.strpath - path to project root"""
    config_file = os.path.join(project_path, file)
    with open(config_file) as cfg:
        return json.loads(cfg.read())


# ALLURE

@hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()
    # result.when == "setup" >> "call" >> "teardown"
    setattr(item, f'result_{result.when}', result)


@fixture(scope='function', autouse=True)
def attach_screenshot_and_trace(get_app_without_auth, request):
    yield
    if request.node.result_call.failed:
        for arg in request.node.funcargs.values():
            if isinstance(arg, App):
                try:
                    get_app_without_auth.context.tracing.stop(path=TRACE_FILE_DIR)
                except Exception:
                    pass
                allure.attach(
                    body=arg.page.screenshot(),
                    name='screenshot.png',
                    attachment_type=allure.attachment_type.PNG)
                allure.attach.file(
                    source=TRACE_FILE_DIR,
                    name="trace.zip",
                    extension="zip")
                break


@fixture(scope='session', autouse=True)
def add_allure_environment_property(request: SubRequest) -> Optional[Callable]:
    """function to add data for allure report in environment.properties"""
    environment_properties = dict()

    def maker(key: str, value: Any):
        environment_properties.update({key: value})

    yield maker
    if not ALLURE_DIR or not path.isdir(ALLURE_DIR) or not environment_properties:
        return
    with open(ALLURE_ENVIRONMENT_PROPERTIES_FILE_DIR, 'w') as _f:
        data = '\n'.join([f'{variable}={value}' for variable, value in environment_properties.items()])
        _f.write(data)


@fixture(autouse=True)
def cenpprop(add_allure_environment_property: Callable, request) -> None:
    add_allure_environment_property('PLATFORM', platform.platform())
    add_allure_environment_property('PYTHON_VERSION', platform.python_version())
    add_allure_environment_property('BROWSER', request.config.getini('browser'))
    add_allure_environment_property('HEADLESS', request.config.getini('headless'))
    add_allure_environment_property('BASE_URL', request.config.getini('base_url'))
