from enum import Enum
from typing import NamedTuple


class UserRole(Enum):
    CUSTOMER = "CUSTOMER_ROLE"
    SUPPLIER = "SUPPLIER_ROLE"
    ADMIN = "ADMIN_ROLE"
    OPERATOR = "OPERATOR_ROLE"


class ProcedureCorp(Enum):
    CORP_ZK = "Запрос котировок (цен)"
    CORP_OK = "Конкурс"
    CORP_ZP = "Запрос предложений"
    CORP_ZPP = "Запрос предложений на повышение"
    CORP_AUC = "Аукцион"
    CORP_PO = "Предварительный отбор"
    CORP_POLKA = "Закупка с полки (закупка в электронном магазине)"


class ProcedureMsp(Enum):
    MSP_ZK = "Запрос котировок МСП"
    MSP_OK = "Конкурс МСП"
    MSP_ZP = "Запрос предложений МСП"
    MSP_AUC = "Аукцион МСП"


class TestUser(NamedTuple):
    name: str
    login: str
    password: str
    role: UserRole
    full_name: str = ""
    short_name: str = ""
    inn: str = ""
    kpp: str = ""
