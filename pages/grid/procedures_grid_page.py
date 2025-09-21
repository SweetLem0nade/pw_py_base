import time

import allure
from loguru import logger
from playwright.sync_api import Page

import settings
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.gridcell import Gridcell
from page_factory.input import Input
from pages.base_page.base_page import BasePage
from pages.grid.text import procedures_grid_text
from pages.locators import Locators


class ProceduresGridPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.lot_list_link = Button(
            page=page,
            locator=f'//td[contains(@class,"x-grid-cell")]//a[.="{procedures_grid_text.LOT_LIST_LINK}"]',
            name=procedures_grid_text.LOT_LIST_LINK,
        )
        self.search_procedure_input = Input(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{procedures_grid_text.SEARCH_PROCEDURE_BUTTON}"]//preceding-sibling::div{Locators.ACTIVE_INPUT}',
            name=procedures_grid_text.SEARCH_PROCEDURE_BUTTON,
        )
        self.search_procedure_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{procedures_grid_text.SEARCH_PROCEDURE_BUTTON}"]',
            name=procedures_grid_text.SEARCH_PROCEDURE_BUTTON,
        )
        self.procedure_name_gridcell = Gridcell(
            page=page,
            locator=f"({Locators.GRIDCELL}/div)[5]",
            name="Наименование закупки",
        )
        self.procedure_number_gridcell = Gridcell(
            page=page,
            locator=f"({Locators.GRIDCELL}/div)[2]",
            name="Номер закупки",
        )

    def __fill_search_procedure_input_and_click(self) -> None:
        self.search_procedure_input.fill(settings.PROCEDURE_NAME, validate_value=True)
        self.search_procedure_button.click()

    @with_logging
    def __is_procedure_shown_in_grid(self):
        """Проверяет отображение процедуры в гриде с повторением при неудаче."""
        max_attempts = 3
        pause_time_sec = 3
        for attempt in range(1, max_attempts + 1):
            try:
                logger.info(f"🔍 Попытка {attempt}/{max_attempts} - поиск процедуры в гриде закупок")
                self.procedure_name_gridcell.should_be_visible()
                self.procedure_name_gridcell.should_have_text(settings.PROCEDURE_NAME)
                self.procedure_number_gridcell.should_be_visible()
                procedure_number = self.procedure_number_gridcell.get_inner_text()
                self.procedure_number_gridcell.should_have_text(procedure_number)
                settings.PROCEDURE_NUMBER = procedure_number
                logger.success(f"✅ Найдена процедура: {settings.PROCEDURE_NUMBER} {settings.PROCEDURE_NAME}")
                return True

            except TimeoutError:
                if attempt < max_attempts:
                    logger.warning(f"⏰ Таймаут в попытке {attempt}. Кликаю кнопку 'Найти' ...")
                    logger.info("👆 Кликаю кнопку 'Найти' ...")
                    self.search_procedure_button.click()
                    logger.info(f"⏳ Ожидание 3 секунды перед повторной попыткой {attempt + 1}...")
                    time.sleep(pause_time_sec)
                else:
                    logger.error("❌ Процедура не найдена после 3 попыток: таймаут ожидания элемента")
                    raise
            except Exception as e:
                if attempt < max_attempts:
                    logger.warning(f"⚠️ Ошибка в попытке {attempt}: {e}")
                    logger.info("👆 Кликаю кнопку 'Найти' ...")
                    self.search_procedure_button.click()
                    logger.info(f"⏳ Ожидание 3 секунды перед повторной попыткой {attempt + 1}...")
                    time.sleep(pause_time_sec)
                else:
                    logger.error(f"❌ Процедура не найдена после 3 попыток: {e}")
                    raise
        return None

    @with_logging
    def search_procedure_in_grid(self):
        with allure.step("Поиск опубликованной процедуры в гриде закупок"):
            self.__fill_search_procedure_input_and_click()
            self.__is_procedure_shown_in_grid()
