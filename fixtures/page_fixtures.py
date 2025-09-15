import os
import shutil

import glamor as allure
import pytest
from from_root import from_root
from playwright.sync_api import sync_playwright, Page

import settings
from pages.auth.auth_bo.auth_bo_page import AuthBackOfficePage
from pages.auth.auth_elk.auth_elk_page import AuthElkPage
from pages.auth.auth_eruz.auth_eruz_page import AuthEruzPage
from pages.grid.procedures_grid import ProceduresPage
from pages.notice_draft.notice_draft_base_page.notice_draft_base_page import (
    NoticeDraftBasePage,
)
from pages.notice_draft.tabs.common_tab.common_tab_base_page import CommonTabPage
from pages.notice_draft.tabs.documentation_tab.documentation_tab_page import (
    DocumentationTabPage,
)
from pages.notice_draft.tabs.lot_list_tab.rq.lot_list_page import LotListPage
from pages.notice_draft.tabs.stage_dates_tab.rq.stages_tab_page import StagesTabPage


@pytest.fixture(scope="session")
@allure.title.setup("Инициализация экземпляра Playwright")
@allure.title.teardown("Удаление экземпляра Playwright")
def get_playwright():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="function", params=settings.BROWSER_TYPE, ids=settings.BROWSER_TYPE)
@allure.title.setup("Создание браузера, контекста и страницы, запуск trace")
@allure.title.teardown("Удаление страницы, контекста, браузера, остановка trace")
def get_browser_page(get_playwright, request):
    browser = request.param
    base_url = settings.BASE_CORP_URL
    headless = settings.IS_HEADLESS
    chromium_profile = from_root("data", "chrome_profile")

    headless = True if headless == "True" else False

    if browser == "chromium":
        bro = get_playwright.chromium.launch_persistent_context(
            user_data_dir=chromium_profile,
            headless=headless,  # Extensions must be run in non-headless mode
            args=settings.BROWSER_ARGS,
            **settings.BROWSER_OPTIONS,
        )
        context = bro  # Persistent context for Chromium
    elif browser == "firefox":
        # Playwright does not support extensions in Firefox, so launch without extension support
        bro = get_playwright.firefox.launch(headless=headless)
        context = bro.new_context(base_url=base_url)
    elif browser == "webkit":
        # Playwright does not support extensions in Webkit, so launch without extension support
        bro = get_playwright.webkit.launch(headless=headless)
        context = bro.new_context(base_url=base_url)
    else:
        assert False, "Неподдерживаемый тип браузера"

    context.set_default_timeout(settings.TIMEOUT)

    try:
        # If it's a persistent context (Chromium), use bro.pages[0], else create a new page
        if browser == "chromium":
            # Add a small delay to allow the persistent context to fully initialize
            import time

            time.sleep(1)
            new_page = bro.pages[0]  # Persistent context automatically starts with a default page
            # Ensure the page is loaded
            new_page.wait_for_load_state("domcontentloaded")
        else:
            new_page = context.new_page()

        # Start tracing
        new_page.context.tracing.start(screenshots=True, snapshots=True, sources=True)

        # Clear storage in a safe way
        try:
            # Navigate to about:blank to ensure we have a valid context
            new_page.goto("about:blank", wait_until="domcontentloaded")
            # Clear storage using evaluate_handle for better error handling
            new_page.evaluate(
                """() => {
                try {
                    if (window.localStorage) window.localStorage.clear();
                    if (window.sessionStorage) window.sessionStorage.clear();
                    const inputs = document.querySelectorAll('input');
                    if (inputs && inputs.length > 0) {
                        inputs.forEach(input => input.value = '');
                    }
                    return true;
                } catch (e) {
                    console.warn('Could not clear storage:', e);
                    return false;
                }
            }"""
            )
        except Exception as e:
            print(f"Warning: Could not clear storage: {e}")

        yield new_page

    finally:
        # This block ensures the cleanup happens even if the test fails
        try:
            # Stop tracing if not already stopped
            if not new_page.is_closed() and hasattr(new_page.context, "tracing"):
                try:
                    new_page.context.tracing.stop(path=settings.TRACE_FILE_DIR)
                except Exception as e:
                    print(f"Warning: Could not stop tracing: {e}")

            # Clear cookies and permissions
            try:
                if not new_page.is_closed():
                    new_page.context.clear_cookies()
                    new_page.context.clear_permissions()
            except Exception as e:
                print(f"Warning: Could not clear cookies/permissions: {e}")

            # Close the page if it's still open
            if not new_page.is_closed():
                try:
                    new_page.close()
                except Exception as e:
                    print(f"Warning: Error closing page: {e}")

            # Close the context if it's still open
            if not context.is_closed():
                try:
                    context.close()
                except Exception as e:
                    print(f"Warning: Error closing context: {e}")

            # Close the browser if it's still connected
            if hasattr(bro, "is_connected") and bro.is_connected():
                try:
                    bro.close()
                except Exception as e:
                    print(f"Warning: Error closing browser: {e}")

        except Exception as e:
            print(f"Error during cleanup: {e}")

        # Force cleanup of any remaining resources
        import gc

        gc.collect()


# Фикстура для очистки профиля Chrome после всех тестов
@pytest.fixture(scope="session", autouse=True)
def cleanup_chrome_profiles():
    yield
    # Очищаем основную папку профиля после всех тестов
    chromium_profile = from_root("data", "chrome_profile")
    try:
        if os.path.exists(chromium_profile):
            shutil.rmtree(chromium_profile, ignore_errors=True)
    except Exception as e:
        print(f"Failed to delete main Chrome profile: {e}")


# Передача экземляров классов страниц под управление playwright
@allure.title.setup(
    "Создание фикстуры auth_elk_page для передачи AuthElkPage в get_browser_page",
    hidden=True,
)
@allure.title.teardown("Удаление фикстуры auth_elk_page", hidden=True)
@pytest.fixture(scope="function")
def auth_elk_page(get_browser_page: Page) -> AuthElkPage:
    # get_browser_page.goto(settings.BASE_AUTH_ELK_CORP_URL)
    return AuthElkPage(get_browser_page)


@allure.title.setup(
    "Создание фикстуры auth_bo_page для передачи AuthPageBackOffice в get_browser_page",
    hidden=True,
)
@allure.title.teardown("Удаление фикстуры auth_bo_page", hidden=True)
@pytest.fixture(scope="function")
def auth_bo_page(get_browser_page: Page) -> AuthBackOfficePage:
    # get_browser_page.goto(settings.BASE_AUTH_BO_CORP_URL)
    return AuthBackOfficePage(get_browser_page)


@allure.title.setup(
    "Создание фикстуры auth_eruz_page для передачи AuthEruzPage в get_browser_page",
    hidden=True,
)
@allure.title.teardown("Удаление фикстуры auth_eruz_page", hidden=True)
@pytest.fixture(scope="function")
def auth_eruz_page(get_browser_page: Page) -> AuthEruzPage:
    return AuthEruzPage(get_browser_page)


@allure.title.setup(
    "Создание фикстуры notice_draft_page для передачи NoticeDraftPage в get_browser_page",
    hidden=True,
)
@allure.title.teardown("Удаление фикстуры notice_draft_page", hidden=True)
@pytest.fixture(scope="function")
def notice_draft_page(get_browser_page: Page) -> NoticeDraftBasePage:
    return NoticeDraftBasePage(get_browser_page)


@allure.title.setup(
    "Создание фикстуры procedures_page для передачи ProceduresPage в get_browser_page",
    hidden=True,
)
@allure.title.teardown("Удаление фикстуры procedures_page", hidden=True)
@pytest.fixture(scope="function")
def procedures_page(get_browser_page: Page) -> ProceduresPage:
    return ProceduresPage(get_browser_page)


@allure.title.setup(
    "Создание фикстуры common_tab_page для передачи CommonTabPage в get_browser_page",
    hidden=True,
)
@allure.title.teardown("Удаление фикстуры common_tab_page", hidden=True)
@pytest.fixture(scope="function")
def common_tab_page(get_browser_page: Page) -> CommonTabPage:
    return CommonTabPage(get_browser_page)


@allure.title.setup(
    "Создание фикстуры stages_tab_page для передачи StagesTabPage в get_browser_page",
    hidden=True,
)
@allure.title.teardown("Удаление фикстуры stages_tab_page", hidden=True)
@pytest.fixture(scope="function")
def stages_tab_page(get_browser_page: Page) -> StagesTabPage:
    return StagesTabPage(get_browser_page)


@allure.title.setup(
    "Создание фикстуры lot_list_page для передачи LotListPage в get_browser_page",
    hidden=True,
)
@allure.title.teardown("Удаление фикстуры lot_list_page", hidden=True)
@pytest.fixture(scope="function")
def lot_list_page(get_browser_page: Page) -> LotListPage:
    return LotListPage(get_browser_page)


@allure.title.setup(
    "Создание фикстуры documentation_tab_page для передачи DocumentationTabPage в get_browser_page",
    hidden=True,
)
@allure.title.teardown("Удаление фикстуры documentation_tab_page", hidden=True)
@pytest.fixture(scope="function")
def documentation_tab_page(get_browser_page: Page) -> DocumentationTabPage:
    return DocumentationTabPage(get_browser_page)


#
@pytest.fixture(autouse=True)
def inject_pages_to_class(
    request,
    auth_elk_page,
    auth_bo_page,
    auth_eruz_page,
    procedures_page,
    notice_draft_page,
    common_tab_page,
    stages_tab_page,
    lot_list_page,
    documentation_tab_page,
):
    """
    автоматическая фикстура для передачи страниц под управлением playwright в тестовые классы
    """
    cls = getattr(request.node, "cls", None)
    if cls is not None:
        cls.auth_elk_page = auth_elk_page
        cls.auth_bo_page = auth_bo_page
        cls.auth_eruz_page = auth_eruz_page
        cls.procedures_page = procedures_page
        cls.notice_draft_page = notice_draft_page
        cls.common_tab_page = common_tab_page
        cls.stages_tab_page = stages_tab_page
        cls.lot_list_page = lot_list_page
        cls.documentation_tab_page = documentation_tab_page

    yield
