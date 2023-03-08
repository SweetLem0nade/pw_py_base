import glamor as allure
from playwright.sync_api import Page

from components.dialog.text import common_dialog_text
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.title import Title


class CommonDialog:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.alert_dialog_title = Title(
            page=page,
            locator=f'//div[@role="alertdialog"]//div[text()="{common_dialog_text.ATTENTION_TITLE}"]',
            name=common_dialog_text.ATTENTION_TITLE
        )
        self.alert_dialog_close_button = Button(
            page=page,
            locator=f'//div[@role="alertdialog"]//a[@role="button"][.="{common_dialog_text.FAMILIARIZED_BTN}"]',
            name=common_dialog_text.FAMILIARIZED_BTN
        )

    def is_alert_dialog_opened(self) -> None:
        self.alert_dialog_title.should_be_visible()
        self.alert_dialog_close_button.should_be_visible()

    def alert_dialog_close(self) -> None:
        self.alert_dialog_close_button.click()
        self.alert_dialog_title.should_not_be_visible()

    @with_logging
    def alert_dialog_apply(self) -> None:
        with allure.step('Закрытие окна с предупреждением'):
            self.is_alert_dialog_opened()
            self.alert_dialog_close()
