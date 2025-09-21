import importlib.metadata
import os
import platform
from collections.abc import Callable
from os import path
from typing import Any

import glamor as allure
import pytest
from _pytest.fixtures import SubRequest
from pytest import hookimpl

import settings


@hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()
    # result.when == "setup" >> "call" >> "teardown"
    setattr(item, f"result_{result.when}", result)


@pytest.fixture(scope="function", autouse=True)
def attach_screenshot_and_trace(request):
    """
    Автоматически добавляет скриншот и trace в allure при падении теста
    """
    yield

    # Работаем только если тест упал
    if not hasattr(request.node, "result_call") or not request.node.result_call.failed:
        return

    # Ищем страницу среди аргументов теста
    for arg in request.node.funcargs.values():
        if hasattr(arg, "page") and hasattr(arg.page, "screenshot"):
            try:
                # Скриншот всегда делаем
                allure.attach(
                    body=arg.page.screenshot(),
                    name="screenshot.png",
                    attachment_type=allure.attachment_type.PNG,
                )

                # Пытаемся прикрепить trace, если он есть
                trace_path = getattr(request.node, "trace_file_path", None)
                if trace_path and os.path.exists(trace_path):
                    allure.attach.file(source=trace_path, name="trace.zip", extension="zip")

            except Exception as e:
                print(f"⚠️ Не удалось прикрепить вложения к allure: {e}")
            break


@pytest.fixture(scope="session", autouse=True)
@allure.title.setup("Инициализация метода для добавления environment.properties в Allure report")
@allure.title.teardown("Добавление environment.properties в Allure report")
def add_allure_environment_property(request: SubRequest) -> Callable | None:
    environment_properties = dict()

    def maker(key: str, value: Any):
        environment_properties.update({key: value})

    yield maker
    if not settings.ALLURE_DIR or not path.isdir(settings.ALLURE_DIR) or not environment_properties:
        return
    with open(settings.ALLURE_ENV_FILE_DIR, "w") as _f:
        data = "\n".join([f"{variable}={value}" for variable, value in environment_properties.items()])
        _f.write(data)


@pytest.fixture(autouse=True)
@allure.title.setup("Добавление значений в файл environment.properties")
def cenpprop(add_allure_environment_property: Callable, request) -> None:
    add_allure_environment_property("BASE_URL", settings.BASE_CORP_URL)
    add_allure_environment_property("BROWSERS", settings.BROWSER_TYPE)
    add_allure_environment_property("HEADLESS", settings.IS_HEADLESS)
    add_allure_environment_property("PYTHON_VERSION", platform.python_version())
    add_allure_environment_property("PLAYWRIGHT_VERSION", importlib.metadata.version("playwright"))
    add_allure_environment_property("ALLURE_VERSION", importlib.metadata.version("allure-pytest"))
    add_allure_environment_property("PLATFORM", platform.platform())
