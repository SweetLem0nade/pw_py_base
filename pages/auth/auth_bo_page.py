import glamor as allure
from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

import settings
from helpers import helper
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.input import Input
from pages.auth.text import auth_page_bo_text
from pages.base_page.base_page import BasePage
from pages.grid.procedures_grid_page import ProceduresGridPage


class AuthBackOfficePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.procedures_page = ProceduresGridPage(page)

        self.__login_bo_input = Input(
            page=page,
            locator='//input[@id="username"]',
            name=auth_page_bo_text.INPUT_PLACEHOLDER_LOGIN,
        )
        self.__password_bo_input = Input(
            page=page,
            locator='//input[@id="password"]',
            name=auth_page_bo_text.INPUT_PLACEHOLDER_PASSWORD,
        )
        self.__login_bo_button = Button(
            page=page,
            locator='//button[@type="submit"]',
            name=auth_page_bo_text.BUTTON_LOGIN,
        )

    @with_logging
    def open_bo_auth_page(self) -> None:
        self.page.goto(settings.BASE_AUTH_BO_CORP_URL)

    @with_logging
    def is_auth_bo_page_opened(self) -> None:
        with allure.step(f"Проверка открытия страницы: {auth_page_bo_text.TITLE_AUTH_BO_PAGE}"):
            self.page.wait_for_url(settings.BASE_AUTH_BO_CORP_URL)
            self.__login_bo_input.should_be_visible()
            self.__password_bo_input.should_be_visible()
            self.__login_bo_button.should_be_visible()
            assert self.page.title() == f"{auth_page_bo_text.TITLE_AUTH_BO_PAGE}"

    @with_logging
    def auth_by_bo(self, user: str) -> None:
        login = helper.get_user_from_env(user=user, key="login")
        password = helper.get_user_from_env(user=user, key="password")
        with allure.step(f'Авторизация в Back Office: "{login} / {password}"'):
            self.__login_bo_input.fill(login)
            self.__password_bo_input.fill(password)
            self.__login_bo_button.click()
            self.page.wait_for_url(settings.BASE_AUTH_BO_CORP_URL)
            self.page.wait_for_load_state(state="networkidle")
            for attempt in range(1, 3):
                try:
                    with allure.step(f"⏳ Ожидание диалогового окна #{attempt}"):
                        self.alert_dialog.alert_dialog_title.wait_with_timeout(timeout=2000)
                        with allure.step(f"⏳ Закрытие диалогового окна #{attempt}"):
                            self.alert_dialog.wait_alert_dialog_click_close()
                            self.page.wait_for_load_state(state="networkidle")
                except PlaywrightTimeoutError:
                    with allure.step(f"❌ Диалоговое окно #{attempt} не найдено, завершение проверки"):
                        break

            actual_title = self.page.title()
            expected_title = settings.BASE_STAND_PAGE_TITLE
            assert actual_title == expected_title, (
                f"❌ Заголовок страницы не совпадает. " f"Ожидалось: '{expected_title}', " f"Получено: '{actual_title}'"
            )
