from dataclasses import asdict
from dataclasses import dataclass

from helpers import helper


@dataclass(kw_only=True)
class Params:
    argnames: str
    argvalues: list
    ids: list


data_test01 = Params(
    argnames='user',
    argvalues=[
        'customer1_testoos',
        'supplier4_rg_post1',
        'operator'
    ],
    ids=[
        f"auth with: {helper.get_user_data('customer1_testoos')[0]}",
        f"auth with: {helper.get_user_data('supplier4_rg_post1')[0]}",
        f"auth with: {helper.get_user_data('operator')[0]}",
    ]
)

auth_by_customer_supplier_operator = asdict(data_test01)
