import inspect
import json
import os
from _datetime import datetime, timedelta
from typing import List, Optional

import pytz as pytz

import settings


def current_time() -> str:
    timezone = pytz.timezone("Europe/Moscow")
    now = datetime.now(timezone)
    date_time_str = now.strftime("%Y%m%d%H%M%S%f")
    return date_time_str


def notice_create_date_current() -> str:
    timezone = pytz.timezone(zone="Europe/Moscow")
    now = datetime.now(timezone)
    date_time_str = now.strftime("%d.%m.%Y")
    return date_time_str


def notice_create_time_plus_value(delta_type, value: float, tz='+03:00') -> str:
    timezone = pytz.timezone(zone="Europe/Moscow")
    now = None
    match delta_type:
        case 'minutes':
            now = datetime.now(tz=timezone) + timedelta(minutes=value)
        case 'hours':
            now = datetime.now(tz=timezone) + timedelta(hours=value)
        case 'days':
            now = datetime.now(tz=timezone) + timedelta(days=value)
        case 'weeks':
            now = datetime.now(tz=timezone) + timedelta(weeks=value)
    date_time_str = now.strftime("%d.%m.%Y %H:%M " + tz)
    return date_time_str


def load_config(project_path: str, file: str) -> dict:
    """request.session.fspath.strpath - path to project root"""
    config_file = os.path.join(project_path, file)
    with open(config_file) as cfg:
        return json.loads(cfg.read())


def get_user_data(user):
    with open(settings.USERS) as file:
        users = json.load(file)['users']
        if user in users:
            return users[user]['login'], users[user]['password'], users[user]['role']
        else:
            raise ValueError(f'В json не найден пользователь {user}')


def get_module_strings(module, num_strings: Optional[int] = None, all_strings: bool = False) -> List[str]:
    strings = [(name, obj) for name, obj in inspect.getmembers(module) if isinstance(obj, str) and name.isupper()]
    source_lines = inspect.getsourcelines(module)[0]
    strings.sort(key=lambda x: next(i for i, line in enumerate(source_lines) if line.strip().startswith(x[0])))
    if all_strings:
        return [x[1] for x in strings]
    else:
        if num_strings is None:
            raise ValueError("num_strings must be specified if all_strings is False")
        return [x[1] for x in strings[:num_strings]]
