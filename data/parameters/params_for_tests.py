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
        f"auth with: {helper.get_user_from_json(user='customer1_testoos', key='login')}",
        f"auth with: {helper.get_user_from_json(user='supplier4_rg_post1', key='login')}",
        f"auth with: {helper.get_user_from_json(user='operator', key='login')}",
    ]
)

auth_by_customer_supplier_operator = asdict(data_test01)
