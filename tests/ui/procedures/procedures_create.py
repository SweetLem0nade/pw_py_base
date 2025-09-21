import glamor as allure
import pytest

from data.parameters import params
from helpers.loguru_decorator import with_logging
from pages.base_page.text import purchase_methods_text
from tests.base_test import TestBase

customer = "CUSTOMER1_TESTOOS"


@allure.epic("UI - Создание процедур")
class TestProceduresCreate(TestBase):
    # @allure.feature("Создание черновиков всех 223 одноэтапных процедур")
    # @allure.story("Создание процедур без ЕИС")
    # @allure.description(
    #     "Авторизация под заказчиком \n"
    #     + 'Открыть меню "Создать закупку" \n'
    #     + 'Выбор способа закупок ЭТП без интеграции ЕИС" \n'
    #     + 'Нажатие на "Создать закупку" \n'
    #     + 'Проверка отображения выбранного способа закупки ЭТП в черновике закупки" \n'
    #     + "Выход из секции через кнопку выхода"
    # )
    # @allure.severity("BLOCKER")
    # @with_logging
    # @pytest.mark.parametrize(**params.all_corp_etp_purchase_methods)
    # @pytest.mark.smoke
    # def test01_create_all_corp_procedure_drafts(self, etp_purchase_method: str):
    #     self.auth_elk_page.open_auth_page()
    #     self.auth_elk_page.auth_by_login_password(user=customer)
    #     self.procedures_grid_page.sidebar_left.tree_procedures_choose_item(
    #         item_type=sidebar_left_text.TREELIST_ITEM_PROCEDURE_CREATE
    #     )
    #     self.procedures_grid_page.sidebar_left.notice_create_dialog.create_draft_by_manual(
    #         etp_purchase_method=etp_purchase_method,
    #         eis_purchase_method=purchase_methods_text.WITHOUT_EIS,
    #     )
    #     self.common_tab_page.etp_purchase_method_text.locator = self.common_tab_page.etp_purchase_method_text_locator(
    #         purchase_method=etp_purchase_method
    #     )
    #     self.common_tab_page.etp_purchase_method_text.name = self.common_tab_page.etp_purchase_method_text_name(
    #         purchase_method=etp_purchase_method
    #     )
    #     with allure.step(f'В черновике закупки отображается "Способ закупки ЭТП": {etp_purchase_method}'):
    #         self.common_tab_page.etp_purchase_method_text.should_be_visible()
    #         self.notice_draft_page.logout_by_link()
    #
    # @allure.feature("Публикация всех 223 одноэтапных процедур")
    # @allure.story("Создание процедур без ЕИС")
    # @allure.description(
    #     "Авторизация под заказчиком \n"
    #     + 'Открыть меню "Создать закупку" \n'
    #     + 'Выбор способа закупок ЭТП без интеграции ЕИС" \n'
    #     + 'Нажатие на "Создать закупку" \n'
    #     + 'Проверка отображения выбранного способа закупки ЭТП в черновике закупки" \n'
    #     + "Выход из секции через кнопку выхода"
    # )
    # @allure.severity("BLOCKER")
    # @with_logging
    # @pytest.mark.parametrize(**params.all_corp_etp_purchase_methods)
    # @pytest.mark.smoke
    # def test02_publish_all_223_1stage_procedures(
    #     self,
    #     etp_purchase_method: str,
    # ):
    #     self.auth_elk_page.open_auth_page()
    #     self.auth_elk_page.auth_by_login_password(user=customer)
    #     self.procedures_grid_page.sidebar_left.tree_procedures_choose_item(
    #         item_type=sidebar_left_text.TREELIST_ITEM_PROCEDURE_CREATE
    #     )
    #     self.procedures_grid_page.sidebar_left.notice_create_dialog.create_draft_by_manual(
    #         etp_purchase_method=etp_purchase_method,
    #         eis_purchase_method=purchase_methods_text.WITHOUT_EIS,
    #     )
    #     self.common_tab_page.etp_purchase_method_text.locator = self.common_tab_page.etp_purchase_method_text_locator(
    #         purchase_method=etp_purchase_method
    #     )
    #     self.common_tab_page.etp_purchase_method_text.name = self.common_tab_page.etp_purchase_method_text_name(
    #         purchase_method=etp_purchase_method
    #     )
    #     with allure.step(f'В черновике закупки отображается "Способ закупки ЭТП": {etp_purchase_method}'):
    #         self.common_tab_page.etp_purchase_method_text.should_be_visible()
    #     self.common_tab_page.fill_tab(check_texts=False, no_public_checkbox=False)
    #     self.stages_tab_page.fill_tab(etp_purchase_method=etp_purchase_method)
    #     self.lot_list_page.LOT_CUSTOMER = customer
    #     self.lot_list_page.add_lot_from_dialog(with_plan=False)
    #     self.lot_list_page.fill_common_tab()
    #     self.lot_list_page.fill_customers_tab()
    #     self.lot_list_page.fill_tru_tab()
    #     self.documentation_tab_page.upload_file(file_path=settings.NOTICE_FILE)
    #     self.documentation_tab_page.footer_button(button_type=notice_draft_base_page_text.FOOTER_PUBLISH_BTN)
    #     self.documentation_tab_page.alert_dialog.wait_alert_dialog2_click_yes()
    #     self.documentation_tab_page.sign_dialog.sign_by_signature_with_choose_plugin(
    #         is_sign_match_user=False, is_m4d=False
    #     )
    #     self.procedures_grid_page.toast_dialog.wait_toast_success_dialog_click_close()
    #     self.procedures_grid_page.search_procedure_in_grid()
    #     self.notice_draft_page.logout_by_link()

    @allure.feature("Публикация всех 223 одноэтапных процедур")
    @allure.story("Создание процедур без ЕИС")
    @allure.description(
        "Авторизация под заказчиком \n"
        + 'Открыть меню "Создать закупку" \n'
        + 'Выбор способа закупок ЭТП без интеграции ЕИС" \n'
        + 'Нажатие на "Создать закупку" \n'
        + 'Проверка отображения выбранного способа закупки ЭТП в черновике закупки" \n'
        + "Выход из секции через кнопку выхода"
    )
    @allure.severity("BLOCKER")
    @with_logging
    @pytest.mark.parametrize(**params.all_corp_etp_purchase_methods)
    @pytest.mark.smoke
    def test01_publish_all_223_1stage_procedures(
        self,
        etp_purchase_method: str,
    ):
        self.auth_service.auth_by_elk(user=customer)
        self.procedure_service.create_procedure223(
            etp_purchase_method=etp_purchase_method,
            eis_purchase_method=purchase_methods_text.WITHOUT_EIS,
            customer=self.lot_list_page.LOT_CUSTOMER,
            is_sign_match_user=False,
            is_m4d=False,
        )


# @allure.feature('Создание процедуры и валидация содержимого вкладок')
# @allure.story('Запрос котировок')
# @allure.description(
#     'Авторизация под заказчиком \n' +
#     'Открыть меню "Создать закупку" \n' +
#     'Создать способ закупки: "Запрос котировок без еис" \n' +
#     'Проверка формы "Редактировать проект закупки" \n' +
#     'Выход из секции через кнопку выхода'
# )
# @allure.severity('NORMAL')
# @pytest.mark.smoke
# @with_logging
# def test02_create_procedure_validate(
#         self,
#         auth_page: AuthPage,
#         procedures_page: ProceduresPage,
#         notice_draft_page: NoticeDraftBasePage,
#         common_tab_page: CommonTabPage,
#         stages_tab_page: StagesTabPage,
#         lot_list_page: LotListPage,
# ):
#     auth_page.auth_by_login_password(
#         user=customer
#     )
#     procedures_page.sidebar_left.tree_procedures_choose_item(
#         item_type=sidebar_left_text.PROCEDURE_CREATE_TREELIST_ITEM
#     )
#     procedures_page.sidebar_left.notice_create_dialog.create_draft(
#         purchase_type=purchase_type_text.CORP_RQ_WITHOUT_EIS
#     )
#     common_tab_page.fill_tab(
#         check_texts=True,
#         no_public_checkbox='uncheck'
#     )
#     stages_tab_page.fill_tab(
#         check_texts=True,
#         is_envelopes=False, is_review=False
#     )
#     lot_list_page.add_lot_from_dialog(check='uncheck')
#     lot_list_page.fill_common_tab()
#     lot_list_page.fill_customers_tab()
#     lot_list_page.fill_tru_tab()
