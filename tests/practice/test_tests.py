import os
import platform
from datetime import datetime
from pathlib import Path
from pages.procedure.enum.notice import CommonInfo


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
    print('\n' + f"text: {CommonInfo.LABEL_SUIZ_VALUE.value}")

# def test_test3():
#     print(platform.python_version_tuple())
#     print(platform.python_version())
#     print(platform.python_build())


