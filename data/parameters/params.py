from dataclasses import asdict, dataclass
from typing import Final

from helpers.helper import get_user_from_env
from pages.base_page.text import purchase_type_text


@dataclass(frozen=True, kw_only=True, slots=True)
class Params:
    """dataclass с данными для параметризованных тестов.

    argnames: Название параметра.
    argvalues: Список значений.
    ids: Описание тестовых данных, соответствующих значениям аргументов.
    """

    argnames: str
    argvalues: list[str]
    ids: list[str]


def _create_auth_params(users: list[str]) -> Params:
    """Вспомогательная функция для создания параметров аутентификации.

    Аргументы:
        users: Список пользователей

    Возвращает:
        Params: Настроенный экземпляр параметров.
    """
    return Params(
        argnames="user",
        argvalues=users,
        ids=[
            f"User: {get_user_from_env(user=user, key='login')} / " f"{get_user_from_env(user=user, key='password')}"
            for user in users
        ],
    )


# Тестовые данные для тестов авторизации (.env)
CUSTOMER_AND_SUPPLIER_USERS: Final[list[str]] = ["CUSTOMER1_TESTOOS", "SUPPLIER4_RG_POST1"]
ADMIN_AND_OPERATOR_USERS: Final[list[str]] = ["ADMIN", "OPERATOR"]
ERUZ_USERS: Final[list[str]] = ["SUPPLIER3_08"]

# Наборы тестовых данных
auth_types_check_test01: Final[Params] = _create_auth_params(CUSTOMER_AND_SUPPLIER_USERS)
auth_types_check_test02: Final[Params] = _create_auth_params(ADMIN_AND_OPERATOR_USERS)
auth_types_check_test03: Final[Params] = _create_auth_params(ERUZ_USERS)

# Список способов закупок
PURCHASE_METHODS: Final[dict[str, str]] = {
    "CORP_ZK": purchase_type_text.CORP_ZK,
    "CORP_OK": purchase_type_text.CORP_OK,
    "CORP_ZP": purchase_type_text.CORP_ZP,
    "CORP_ZPP": purchase_type_text.CORP_ZPP,
    "CORP_AUC": purchase_type_text.CORP_AUC,
    "CORP_PO": purchase_type_text.CORP_PO,
}

procedures_base_test01: Final[Params] = Params(
    argnames="etp_purchase_method", argvalues=list(PURCHASE_METHODS.values()), ids=list(PURCHASE_METHODS.keys())
)

# Экспорт словарей для обеспечения обратной совместимости
auth_by_customer_by_supplier: Final[dict] = asdict(auth_types_check_test01)
auth_bo_by_admin_by_operator: Final[dict] = asdict(auth_types_check_test02)
auth_eruz_by_supplier: Final[dict] = asdict(auth_types_check_test03)
all_corp_etp_purchase_methods: Final[dict] = asdict(procedures_base_test01)
