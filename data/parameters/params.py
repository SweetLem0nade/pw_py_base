from dataclasses import asdict
from dataclasses import dataclass

from helpers import helper
from pages.base_page.text import purchase_type_text


@dataclass(kw_only=True)
class Params:
    argnames: str
    argvalues: list
    ids: list


auth_types_check_test01 = Params(
    argnames='user',
    argvalues=[
        'customer1_testoos',
        'supplier4_rg_post1'
    ],
    ids=[
        f" User: {helper.get_user_from_json(user='customer1_testoos', key='login')} "
        f"/ {helper.get_user_from_json(user='customer1_testoos', key='password')}",

        f" User: {helper.get_user_from_json(user='supplier4_rg_post1', key='login')} "
        f"/ {helper.get_user_from_json(user='supplier4_rg_post1', key='password')}",
    ]
)

auth_types_check_test02 = Params(
    argnames='user',
    argvalues=[
        'admin',
        'operator'
    ],
    ids=[
        f" User: {helper.get_user_from_json(user='admin', key='login')} "
        f"/ {helper.get_user_from_json(user='admin', key='password')}",

        f" User: {helper.get_user_from_json(user='operator', key='login')} "
        f"/ {helper.get_user_from_json(user='operator', key='password')}",
    ]
)

auth_types_check_test03 = Params(
    argnames='user',
    argvalues=[
        'supplier3_08'
    ],
    ids=[
        f" User: {helper.get_user_from_json(user='supplier3_08', key='login')} "
        f"/ {helper.get_user_from_json(user='supplier3_08', key='password')}",
    ]
)

procedures_base_test01 = Params(
    argnames='etp_purchase_method',
    argvalues=[
        purchase_type_text.CORP_ZK,
        purchase_type_text.CORP_OK,
        purchase_type_text.CORP_ZP,
        purchase_type_text.CORP_ZPP,
        purchase_type_text.CORP_AUC,
        purchase_type_text.CORP_PO,
    ],
    ids=[
        'CORP_ZK',
        'CORP_OK',
        'CORP_ZP',
        'CORP_ZPP',
        'CORP_AUC',
        'CORP_PO',
    ]
)

auth_by_customer_by_supplier = asdict(auth_types_check_test01)
auth_bo_by_admin_by_operator = asdict(auth_types_check_test02)
auth_eruz_by_supplier = asdict(auth_types_check_test03)

all_corp_etp_purchase_methods = asdict(procedures_base_test01)
