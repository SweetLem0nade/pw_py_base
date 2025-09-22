import pytest

from data.parameters.config import ADMIN, CORP_PROCEDURES, CUSTOMER1, MSP_PROCEDURES, OPERATOR, SUPPLIER1, SUPPLIER6

CUSTOMER1_SUPPLIER6_PARAMS = (
    "user",
    [
        pytest.param(CUSTOMER1, id=f"{CUSTOMER1.login} / {CUSTOMER1.password}"),
        pytest.param(SUPPLIER6, id=f"{SUPPLIER6.login} / {SUPPLIER6.password}"),
    ],
)

ADMIN_OPERATOR_PARAMS = (
    "user",
    [
        pytest.param(ADMIN, id=f"{ADMIN.login} / {ADMIN.password}"),
        pytest.param(OPERATOR, id=f"{OPERATOR.login} / {OPERATOR.password}"),
    ],
)

SUPPLIER1_PARAMS = ("user", [pytest.param(SUPPLIER1, id=f"{SUPPLIER1.login} / {SUPPLIER1.password}")])

PURCHASE_CORP_PARAMS = ("etp_corp_purchase_method", CORP_PROCEDURES)
PURCHASE_MSP_PARAMS = ("etp_msp_purchase_method", MSP_PROCEDURES)
