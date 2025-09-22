import glamor as allure
import pytest

from data.parameters.params import PURCHASE_CORP_PARAMS
from helpers.loguru_decorator import with_logging
from pages.base_page.text import purchase_methods_text
from services.auth_service import AuthService
from services.procedure_service import ProcedureService

customer = "CUSTOMER1_TESTOOS"


@allure.epic("UI - Создание процедур")
class TestProceduresCreate:

    @allure.feature("Публикация всех 223 одноэтапных процедур")
    @allure.story("Создание процедур без ЕИС")
    @allure.description(
        "Авторизация под заказчиком \n"
        + 'Открыть меню "Создать закупку" \n'
        + 'Выбор способа закупок ЭТП без интеграции ЕИС" \n'
        + 'Нажатие на "Создать закупку" \n'
        + "Выход из секции по прямой ссылке"
    )
    @allure.severity("BLOCKER")
    @with_logging
    @pytest.mark.parametrize(*PURCHASE_CORP_PARAMS)
    @pytest.mark.smoke
    def test01_publish_all_223_1stage_procedures(self, service_factory, etp_corp_purchase_method):
        from data.parameters.config import CUSTOMER1

        auth_service = service_factory.create(AuthService)
        procedure_service = service_factory.create(ProcedureService)
        auth_service.auth_by_elk(user=CUSTOMER1)
        procedure_service.create_procedure223(
            etp_purchase_method=etp_corp_purchase_method.value,
            eis_purchase_method=purchase_methods_text.WITHOUT_EIS,
            customer=CUSTOMER1,
            is_sign_match_user=False,
            is_m4d=False,
        )
        auth_service.logout_by_sidebar()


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
