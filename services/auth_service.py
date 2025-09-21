import glamor as allure
from playwright.sync_api import Page

from helpers.loguru_decorator import with_logging
from pages.auth.auth_bo_page import AuthBackOfficePage
from pages.auth.auth_elk_page import AuthElkPage
from pages.auth.auth_eruz_page import AuthEruzPage
from pages.base_page.base_page import BasePage
from pages.grid.procedures_grid_page import ProceduresGridPage


class AuthService:
    def __init__(self, page: Page):
        self.page = page
        self.auth_elk_page = AuthElkPage(self.page)
        self.auth_bo_page = AuthBackOfficePage(self.page)
        self.auth_eruz_page = AuthEruzPage(self.page)
        self.procedures_grid_page = ProceduresGridPage(self.page)
        self.base_page = BasePage(self.page)

    @with_logging
    @allure.step("Авторизация через ЕЛК")
    def auth_by_elk(self, user: str) -> None:
        self.auth_elk_page.open_auth_page()
        self.auth_elk_page.is_auth_page_opened()
        self.auth_elk_page.auth_by_login_password(user=user)

    @with_logging
    @allure.step("Авторизация через Back Office")
    def auth_by_bo(self, user: str) -> None:
        self.auth_bo_page.open_bo_auth_page()
        self.auth_bo_page.is_auth_bo_page_opened()
        self.auth_bo_page.auth_by_bo(user=user)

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
    @allure.step("Логаут из интерфейса")
    def logout_bo_by_sidebar(self) -> None:
        self.procedures_grid_page.header.sidebar_right.logout()
        self.auth_bo_page.is_auth_bo_page_opened()

    @with_logging
    @allure.step("Логаут по прямой ссылке")
    def logout_by_link(self) -> None:
        self.base_page.logout_by_link()
        self.auth_elk_page.is_auth_page_opened()

    # TODO перенести в тесты методы
