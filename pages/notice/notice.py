import allure
from loguru import logger
from playwright.sync_api import Page

from help import helper
from help.loguru_decorator import with_logging
from pages.notice.enum import e_notice_rq


class Notice:
    def __init__(self, page: Page):
        self.page = page
        self.procedure_name = ('TEST' + f'{helper.current_time}')
        self.tab_scroller_left = "//div[contains(@class,'x-box-scroller-left')][not(contains(@style,'display:none'))]"
        self.tab_scroller_right = "//div[contains(@class,'x-box-scroller-right')][not(contains(@style,'display:none'))]"
        self.validate_container = "(//div[.='Редактировать проект закупки']/parent::div)[1]"

    @with_logging
    @allure.step("Проверка формы 'Редактировать проект закупки'")
    def check_edit_draft_form(self):
        self.page.locator(self.validate_container).wait_for()
        #
        # # валидация даты создания извещения
        # create_time_text = Helper.notice_create_time_current()
        # create_time_text_minus_minute = Helper.notice_create_time_plus_value(delta_type='minutes', value=-1)
        # try:
        #     with allure.step(f"Проверка времени создания/обновления извещения: {create_time_text}"):
        #         assert (self
        #                 .page.get_by_role("tabpanel", name=Tab.COMMON_INFO)
        #                 .get_by_text(create_time_text, exact=True)
        #                 .first.is_visible()
        #                 ), '\n' + f"Ожидаемый текст не найден: {create_time_text}"
        #         logger.info(f"[Успешно найдена дата]: {create_time_text}")
        # except Exception:
        #     logger.error(f"[Не найдена дата]: {create_time_text}, пробуем добавать 1 минуту и проверить еще раз")
        #     with allure.step(f"Проверка времени создания/обновления извещения: {create_time_text_minus_minute}"):
        #         assert (self
        #                 .page.get_by_role("tabpanel", name=Tab.COMMON_INFO)
        #                 .get_by_text(create_time_text_minus_minute, exact=True)
        #                 .first.is_visible()
        #                 ), '\n' + f"Ожидаемый текст не найден: {create_time_text_minus_minute}"
        #         logger.info(f"[Успешно найдена дата]: {create_time_text_minus_minute}")

        # валидация текста всей вкладки
        enum_list = list(map(lambda x: x.value, e_notice_rq.CommonInfo._member_map_.values()))
        suiz_text = self.page.url[-6:]
        enum_list.insert(6, suiz_text)
        n = 0
        for i in enum_list:
            with allure.step(f'Проверка текста: {enum_list[n]}'):
                assert (self
                        .page.get_by_role('tabpanel', name=e_notice_rq.Tab.COMMON_INFO)
                        .get_by_text(i, exact=True)
                        .first.is_visible()
                        ), '\n' + f'[{self.check_edit_draft_form.__name__}] -> Не найден текст: {enum_list[n]}'
                logger.info(f'[{self.check_edit_draft_form.__name__}] -> Найден текст: {enum_list[n]}')
                n += 1

    @with_logging
    @allure.step('Проверка вкладки: Общая информация')
    def check_draft_form(self, tab_type, text):
        """
        :param tab_type: тестируемая вкладка
        :param text: ожидаемый текст
        """
        with allure.step(f'Проверка текста: {text}'):
            self.page.locator(self.validate_container).wait_for()

            assert (self
                    .page.get_by_role('tabpanel', name=tab_type)
                    .get_by_text(text, exact=True)
                    .first.is_visible()
                    ), '\n' + f'Ожидаемый текст не найден: {text}'
            logger.info(f'[Успешно найден текст]: {text}')
            return self

    @with_logging
    @allure.step('Вкладка: {tab_type}')
    def procedure_tab(self, tab_type):
        match tab_type:
            case e_notice_rq.Tab.COMMON_INFO:
                self.page.get_by_role('tab', name=e_notice_rq.Tab.COMMON_INFO).click()
            case e_notice_rq.Tab.PUBLICTION_ORDER:
                self.page.get_by_role('tab', name=e_notice_rq.Tab.PUBLICTION_ORDER).click()
            case e_notice_rq.Tab.LOT_LIST:
                self.page.get_by_role('tab', name=e_notice_rq.Tab.LOT_LIST).click()
            case e_notice_rq.Tab.DOCUMENTATION:
                self.page.get_by_role('tab', name=e_notice_rq.Tab.DOCUMENTATION).click()
            case e_notice_rq.Tab.INTEGRATION_EIS:
                self.page.get_by_role('tab', name=e_notice_rq.Tab.INTEGRATION_EIS).click()
            case e_notice_rq.Tab.DELAYED_PUBLICATION_ERRORS:
                self.page.get_by_role('tab', name=e_notice_rq.Tab.DELAYED_PUBLICATION_ERRORS).click()
            case 'scroller_left':
                self.page.locator(self.tab_scroller_left).hover()
                self.page.mouse.down()
                self.page.wait_for_timeout(3000)
                self.page.mouse.up()
            case 'scroller_right':
                self.page.locator(self.tab_scroller_right).hover()
                self.page.locator(self.tab_scroller_right).all_text_contents()
                self.page.mouse.down()
                self.page.wait_for_timeout(3000)
                self.page.mouse.up()
        return self

    @with_logging
    @allure.step('Кнопка (footer): {button_type}')
    def footer_button(self, button_type):
        match button_type:
            case e_notice_rq.Footer.BUTTON_CLOSE:
                self.page.get_by_role('button', name=e_notice_rq.Footer.BUTTON_CLOSE).click()
            case e_notice_rq.Footer.BUTTON_SAVE:
                self.page.get_by_role('button', name=e_notice_rq.Footer.BUTTON_SAVE).click()
            case e_notice_rq.Footer.BUTTON_PUBLISH:
                self.page.get_by_role('button', name=e_notice_rq.Footer.BUTTON_PUBLISH).click()
        return self

    # Общая информация
    @with_logging
    @allure.step('Наименование закупки: {self.procedure_name}')
    def procedure_title(self):
        self.page.get_by_label(e_notice_rq.CommonInfo.LABEL_PROCEDURE_NAME).fill(self.procedure_name)
        return self

    # Порядок размещения
    # Список лотов
    # Документация
