import os

from data.parameters.models import ProcedureCorp, ProcedureMsp, TestUser, UserRole


def get_env_user(name: str) -> TestUser:
    """Загрузка пользователей из env"""
    return TestUser(
        name=name,
        login=os.environ.get(f"{name}_LOGIN", ""),
        password=os.environ.get(f"{name}_PASSWORD", ""),
        role=UserRole(os.environ.get(f"{name}_ROLE", "")),
        full_name=os.environ.get(f"{name}_FULL_NAME", ""),
        short_name=os.environ.get(f"{name}_SHORT_NAME", ""),
        inn=os.environ.get(f"{name}_INN", ""),
        kpp=os.environ.get(f"{name}_KPP", ""),
    )


# Пользователи
CUSTOMER1 = get_env_user("CUSTOMER1_TESTOOS")
CUSTOMER2 = get_env_user("CUSTOMER2_RG_ZAK20")
DEFAULT_LOT_CUSTOMER = get_env_user("CUSTOMER1_TESTOOS")

SUPPLIER1 = get_env_user("SUPPLIER1_03")
SUPPLIER2 = get_env_user("SUPPLIER2_06")
SUPPLIER3 = get_env_user("SUPPLIER3_08")
SUPPLIER4 = get_env_user("SUPPLIER4_10")
SUPPLIER5 = get_env_user("SUPPLIER5_15")
SUPPLIER6 = get_env_user("SUPPLIER6_RG_POST1")

OPERATOR = get_env_user("OPERATOR")
ADMIN = get_env_user("ADMIN")

# Группы пользователей
CUSTOMERS = [CUSTOMER1, CUSTOMER2]
SUPPLIERS = [SUPPLIER1, SUPPLIER2, SUPPLIER3, SUPPLIER4, SUPPLIER5, SUPPLIER6]
ADMINS = [ADMIN]
OPERATORS = [OPERATOR]

# Типы закупок
CORP_PROCEDURES = list(ProcedureCorp)
MSP_PROCEDURES = list(ProcedureMsp)
