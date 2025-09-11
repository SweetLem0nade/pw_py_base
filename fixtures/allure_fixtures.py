import importlib.metadata
import platform
from os import path
from typing import Any, Optional
from typing import Callable

import glamor as allure
import pytest
from _pytest.fixtures import SubRequest
from pytest import hookimpl

import settings
from pages.base_page.base_page import BasePage


@hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()
    # result.when == "setup" >> "call" >> "teardown"
    setattr(item, f'result_{result.when}', result)


@pytest.fixture(scope='function', autouse=True)
@allure.title.setup('Инициализация метода для добавления скриншота и архива trace.zip в Allure report')
@allure.title.teardown('Добавление скриншота и архива trace.zip в Allure report')
def attach_screenshot_and_trace(get_browser_page, request):
    yield
    if request.node.result_call.failed:
        for arg in request.node.funcargs.values():
            if isinstance(arg, BasePage):
                try:
                    get_browser_page.context.tracing.stop(path=settings.TRACE_FILE_DIR)
                except Exception:
                    pass
                allure.attach(
                    body=arg.page.screenshot(),
                    name='screenshot.png',
                    attachment_type=allure.attachment_type.PNG)
                allure.attach.file(
                    source=settings.TRACE_FILE_DIR,
                    name="trace.zip",
                    extension="zip")
                break


@pytest.fixture(scope='session', autouse=True)
@allure.title.setup('Инициализация метода для добавления environment.properties в Allure report')
@allure.title.teardown('Добавление environment.properties в Allure report')
def add_allure_environment_property(request: SubRequest) -> Optional[Callable]:
    """function to add data for allure report in environment.properties"""
    environment_properties = dict()

    def maker(key: str, value: Any):
        environment_properties.update({key: value})

    yield maker
    if not settings.ALLURE_DIR or not path.isdir(settings.ALLURE_DIR) or not environment_properties:
        return
    with open(settings.ALLURE_ENV_FILE_DIR, 'w') as _f:
        data = '\n'.join([f'{variable}={value}' for variable, value in environment_properties.items()])
        _f.write(data)


@pytest.fixture(autouse=True)
@allure.title.setup('Добавление значений в файл environment.properties')
def cenpprop(add_allure_environment_property: Callable, request) -> None:
    add_allure_environment_property('BASE_URL', settings.BASE_CORP_URL)
    add_allure_environment_property('BROWSERS', settings.BROWSER_TYPE)
    add_allure_environment_property('HEADLESS', settings.IS_HEADLESS)
    add_allure_environment_property('PYTHON_VERSION', platform.python_version())
    add_allure_environment_property('PLAYWRIGHT_VERSION', importlib.metadata.version('playwright'))
    add_allure_environment_property('ALLURE_VERSION', importlib.metadata.version('allure-pytest'))
    add_allure_environment_property('PLATFORM', platform.platform())
