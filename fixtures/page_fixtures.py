import glamor as allure
from _pytest.fixtures import fixture
from playwright.sync_api import sync_playwright, Page

import settings
from pages.auth.auth_page import AuthPage
from pages.notice.common_tab.rq.common_tab_page import CommonTabPage
from pages.notice.lot_list_tab.rq.lot_list_page import LotListPage
from pages.notice.notice_draft_base_page import NoticeDraftBasePage
from pages.notice.stage_dates_tab.rq.stages_tab_page import StagesTabPage
from pages.procedures.procedures_page import ProceduresPage


@fixture(scope='session')
@allure.title.setup('Создание экземпляра Playwright')
@allure.title.teardown('Удаление экземпляра Playwright')
def get_playwright():
    with sync_playwright() as playwright:
        yield playwright


@fixture(scope='function', params=[settings.BROWSER_TYPE], ids=[settings.BROWSER_TYPE])
@allure.title.setup('Создание браузера, контекста и страницы, запуск trace')
@allure.title.teardown('Удаление страницы, контекста, браузера, остановка trace')
def get_browser_page(get_playwright, request):
    browser = request.param
    base_url = settings.BASE_URL
    headless = settings.IS_HEADLESS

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

    context = bro.new_context(base_url=base_url, **settings.BROWSER_OPTIONS)
    context.set_default_timeout(settings.TIMEOUT)
    new_page = context.new_page()
    new_page.context.tracing.start(screenshots=True, snapshots=True, sources=True)
    new_page.goto(settings.BASE_URL)
    yield new_page
    try:
        new_page.context.tracing.stop(path=settings.TRACE_FILE_DIR)
    except Exception:
        pass
    new_page.close()
    new_page.context.close()
    bro.close()


@allure.title.setup('Создание экземпляра страницы AuthPage', hidden=True)
@allure.title.teardown('Удаление экземпляра страницы AuthPage', hidden=True)
@fixture(scope='function')
def auth_page(get_browser_page: Page) -> AuthPage:
    return AuthPage(get_browser_page)


@allure.title.setup('Создание экземпляра страницы NoticeDraftPage', hidden=True)
@allure.title.teardown('Удаление экземпляра страницы NoticeDraftPage', hidden=True)
@fixture(scope='function')
def notice_draft_page(get_browser_page: Page) -> NoticeDraftBasePage:
    return NoticeDraftBasePage(get_browser_page)


@allure.title.setup('Создание экземпляра страницы ProceduresPage', hidden=True)
@allure.title.teardown('Удаление экземпляра страницы ProceduresPage', hidden=True)
@fixture(scope='function')
def procedures_page(get_browser_page: Page) -> ProceduresPage:
    return ProceduresPage(get_browser_page)


@allure.title.setup('Создание экземпляра страницы CommonTabPage', hidden=True)
@allure.title.teardown('Удаление экземпляра страницы CommonTabPage', hidden=True)
@fixture(scope='function')
def common_tab_page(get_browser_page: Page) -> CommonTabPage:
    return CommonTabPage(get_browser_page)


@allure.title.setup('Создание экземпляра страницы StagesTabPage', hidden=True)
@allure.title.teardown('Удаление экземпляра страницы StagesTabPage', hidden=True)
@fixture(scope='function')
def stages_tab_page(get_browser_page: Page) -> StagesTabPage:
    return StagesTabPage(get_browser_page)


@allure.title.setup('Создание экземпляра страницы LotListPage', hidden=True)
@allure.title.teardown('Удаление экземпляра страницы LotListPage', hidden=True)
@fixture(scope='function')
def lot_list_page(get_browser_page: Page) -> LotListPage:
    return LotListPage(get_browser_page)
