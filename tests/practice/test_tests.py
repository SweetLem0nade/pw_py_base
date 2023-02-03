
from datetime import datetime
from data.data_test import Test_01
from pages.procedure.enum.notice_rq import CommonInfo
from loguru import logger


def test_test1():
    tz = '+03:00'
    now = datetime.now()
    date_time_str = now.strftime("%d.%m.%Y %H:%M " + tz)
    print('\n' + date_time_str.__str__())


def test_test2():
    # print('\n' + f"text: {CommonInfo._member_names_}")
    # print('\n' + f"text: {CommonInfo._member_map_}")
    # print('\n' + f"text: {CommonInfo._member_map_.items()}")
    # print('\n' + f"text: {CommonInfo._member_map_.values()}")
    list_enum = list(map(lambda x: x.value, CommonInfo._member_map_.values()))
    print('\n' + f"text: {list_enum}")
    print('\n' + f"text: {CommonInfo.LABEL_SUIZ.value}")


def test_test3():
    logger.info(Test_01.argnames)
    logger.info(Test_01.argvalues)
    logger.info(Test_01.ids)
    logger.info(Test_01.__dict__)


