import json
import os
from _datetime import datetime, timedelta

import pytz as pytz


def current_time() -> str:
    timezone = pytz.timezone("Europe/Moscow")
    now = datetime.now(timezone)
    date_time_str = now.strftime("%Y%m%d%H%M%S%f")
    return date_time_str.__str__()


def notice_create_time_current(tz='+03:00') -> str:
    timezone = pytz.timezone(zone="Europe/Moscow")
    now = datetime.now(timezone)
    date_time_str = now.strftime("%d.%m.%Y %H:%M " + tz)
    return date_time_str.__str__()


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
    return date_time_str.__str__()


def get_suiz_value(self) -> str:
    suiz_text = self.page.url[-6:]
    return suiz_text


def load_config(project_path: str, file: str) -> dict:
    """request.session.fspath.strpath - path to project root"""
    config_file = os.path.join(project_path, file)
    with open(config_file) as cfg:
        return json.loads(cfg.read())
