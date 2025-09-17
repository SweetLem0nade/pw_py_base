import allure
from loguru import logger
from playwright.sync_api import Page

from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.title import Title
from pages.locators import Locators
from pages.page_components.dialog.text import toast_dialog_text


class ToastDialog:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.__toast_dialog_result_success_title = Title(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG}//div[text()="{toast_dialog_text.TITLE_SUCCESS}"]',
            name=toast_dialog_text.TITLE_SUCCESS,
        )
        self.__toast_dialog_close_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG}//div[text()="{toast_dialog_text.TITLE_SUCCESS}"]//parent::div//following-sibling::div[@data-qtip="{toast_dialog_text.BUTTON_QTIP_CLOSE}"]',
            name=toast_dialog_text.BUTTON_CLOSE,
        )

    def __wait_toast_success_dialog_opened(self) -> None:
        self.__toast_dialog_result_success_title.wait_for()
        self.__toast_dialog_close_button.wait_for()

    def __alert_toast_close(self) -> None:
        self.__toast_dialog_close_button.click()
        self.__toast_dialog_result_success_title.should_not_be_visible()

    @with_logging
    def wait_toast_success_dialog(self) -> None:
        with allure.step(f"Ожидание всплывающего окна {toast_dialog_text.TITLE_SUCCESS}"):
            self.__wait_toast_success_dialog_opened()
            logger.info(f"Всплывающее окно {toast_dialog_text.TITLE_SUCCESS} отображено")

    @with_logging
    def wait_toast_success_dialog_click_close(self) -> None:
        with allure.step(f"Закрытие всплывающего окна {toast_dialog_text.TITLE_SUCCESS}"):
            self.__wait_toast_success_dialog_opened()
            self.__alert_toast_close()
            logger.info("Всплывающее информационное окно закрыто")
