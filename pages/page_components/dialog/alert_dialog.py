import glamor as allure
from loguru import logger
from playwright.sync_api import Page

from pages.page_components.dialog.text import alert_dialog_text
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.title import Title
from pages.locators import Locators


class AlertDialog:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.alert_dialog_title = Title(
            page=page,
            locator=f'{Locators.ACTIVE_ALERT_DIALOG}//div[text()="{alert_dialog_text.TITLE_ATTENTION}"]',
            name=alert_dialog_text.TITLE_ATTENTION,
        )
        self.__alert_dialog_close_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_ALERT_DIALOG}//div[text()="{alert_dialog_text.TITLE_ATTENTION}"]'
            f'/parent::div/following-sibling::div[@data-qtip="{alert_dialog_text.BUTTON_QTIP_CLOSE}"]',
            name=alert_dialog_text.BUTTON_CLOSE,
        )
        self.__alert_dialog2_title = Title(
            page=page,
            locator=f'{Locators.ACTIVE_ALERT_DIALOG}//div[text()="{alert_dialog_text.TITLE_ATTENTION_2}"]',
            name=alert_dialog_text.TITLE_ATTENTION_2,
        )
        self.__alert_dialog2_close_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_ALERT_DIALOG}//div[text()="{alert_dialog_text.TITLE_ATTENTION_2}"]'
            f'/parent::div/following-sibling::div[@data-qtip="{alert_dialog_text.BUTTON_QTIP_CLOSE}"]',
            name=alert_dialog_text.BUTTON_CLOSE,
        )
        self.__alert_dialog2_yes_button = Button(
            page=page,
            locator=f'//span[.="{alert_dialog_text.BUTTON_YES}"]//parent::a[@role="button"]{Locators.NOT_HIDDEN_NOT_DISABLED}',
            name=alert_dialog_text.BUTTON_CLOSE,
        )
        self.__alert_dialog2_no_button = Button(
            page=page,
            locator=f'//span[.="{alert_dialog_text.BUTTON_NO}"]//parent::a[@role="button"]{Locators.NOT_HIDDEN_NOT_DISABLED}',
            name=alert_dialog_text.BUTTON_CLOSE,
        )

    def __wait_alert_dialog_opened(self) -> None:
        self.alert_dialog_title.wait_for()
        self.__alert_dialog_close_button.wait_for()

    def __alert_dialog_close(self) -> None:
        self.__alert_dialog_close_button.click()
        self.alert_dialog_title.should_not_be_visible()

    def __wait_alert_dialog2_opened(self) -> None:
        self.__alert_dialog2_title.wait_for()
        self.__alert_dialog2_close_button.wait_for()

    def __alert_dialog2_close(self) -> None:
        self.__alert_dialog2_close_button.click()
        self.__alert_dialog2_title.should_not_be_visible()

    def __alert_dialog2_yes(self) -> None:
        self.__alert_dialog2_yes_button.click()
        self.__alert_dialog2_title.should_not_be_visible()

    def __alert_dialog2_no(self) -> None:
        self.__alert_dialog2_no_button.click()
        self.__alert_dialog2_title.should_not_be_visible()

    @with_logging
    def wait_alert_dialog_click_close(self) -> None:
        with allure.step("Закрытие окна с предупреждением"):
            self.__wait_alert_dialog_opened()
            self.__alert_dialog_close()
            logger.info("Диалоговое окно закрыто")

    @with_logging
    def wait_alert_dialog2_click_close(self) -> None:
        with allure.step("Закрытие окна с предупреждением"):
            self.__wait_alert_dialog2_opened()
            self.__alert_dialog_close()
            logger.info("Диалоговое окно закрыто")

    @with_logging
    def wait_alert_dialog2_click_yes(self) -> None:
        with allure.step("Закрытие окна с предупреждением"):
            self.__wait_alert_dialog2_opened()
            self.__alert_dialog2_yes()
            logger.info("Диалоговое окно закрыто")

    @with_logging
    def wait_alert_dialog2_click_no(self) -> None:
        with allure.step("Закрытие окна с предупреждением"):
            self.__wait_alert_dialog2_opened()
            self.__alert_dialog2_no()
            logger.info("Диалоговое окно закрыто")
