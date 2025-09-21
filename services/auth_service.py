import allure
from playwright.sync_api import Page

from helpers.loguru_decorator import with_logging
from pages.auth.auth_bo_page import AuthBackOfficePage
from pages.auth.auth_elk_page import AuthElkPage
from pages.auth.auth_eruz_page import AuthEruzPage
from pages.grid.procedures_grid_page import ProceduresGridPage
from pages.notice_draft.notice_draft_base_page.notice_draft_base_page import NoticeDraftBasePage


class AuthService:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.auth_bo_page = AuthBackOfficePage(page)
        self.auth_elk_page = AuthElkPage(page)
        self.auth_eruz_page = AuthEruzPage(page)
        self.procedures_grid_page = ProceduresGridPage(page)
        self.notice_draft_page = NoticeDraftBasePage(page)

    @with_logging
    @allure.step("Авторизация через Back Office")
    def auth_by_back_office(self, user: str) -> None:
        self.auth_bo_page.open_bo_auth_page()
        self.auth_bo_page.is_auth_bo_page_opened()
        self.auth_bo_page.auth_by_bo(user=user)

    @with_logging
    @allure.step("Авторизация через ЕЛК")
    def auth_by_elk(self, user: str) -> None:
        self.auth_elk_page.open_auth_page()
        self.auth_elk_page.is_auth_page_opened()
        self.auth_elk_page.auth_by_login_password(user=user)

    @with_logging
    @allure.step("Авторизация через ЕРУЗ")
    def auth_by_eruz(self, user: str) -> None:
        self.auth_elk_page.open_auth_page()
        self.auth_elk_page.is_auth_page_opened()
        self.auth_elk_page.click_eruz_button()
        self.auth_eruz_page.auth_by_eruz(user=user)

    @with_logging
    @allure.step("Логаут из интерфейса")
    def logout_by_sidebar(self) -> None:
        self.procedures_grid_page.header.sidebar_right.logout()
        self.auth_elk_page.is_auth_page_opened()

    @with_logging
    @allure.step("Логаут по прямой ссылке")
    def logout_by_link(self) -> None:
        self.notice_draft_page.logout_by_link()
        self.auth_elk_page.is_auth_page_opened()

    # TODO перенести в тесты методы
