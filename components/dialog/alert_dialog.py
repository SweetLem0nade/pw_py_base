import glamor as allure
from playwright.sync_api import Page

from components.dialog.text import alert_dialog_text
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.title import Title


class AlertDialog:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.__alert_dialog_title = Title(
            page=page,
            locator=f'//div[@role="alertdialog"]//div[text()="{alert_dialog_text.ATTENTION_TITLE}"]',
            name=alert_dialog_text.ATTENTION_TITLE
        )
        self.__alert_dialog_close_button = Button(
            page=page,
            locator=f'//div[@role="alertdialog"]//a[@role="button"][.="{alert_dialog_text.FAMILIARIZED_BTN}"]',
            name=alert_dialog_text.FAMILIARIZED_BTN
        )

    def __is_alert_dialog_opened(self) -> None:
        self.__alert_dialog_title.should_be_visible()
        self.__alert_dialog_close_button.should_be_visible()

    def __alert_dialog_close(self) -> None:
        self.__alert_dialog_close_button.click()
        self.__alert_dialog_title.should_not_be_visible()

    @with_logging
    def alert_dialog_apply(self) -> None:
        with allure.step('Закрытие окна с предупреждением'):
            self.__is_alert_dialog_opened()
            self.__alert_dialog_close()
