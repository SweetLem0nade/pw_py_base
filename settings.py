from from_root import from_root

REPORTS_DIR = from_root('tests', '.reports')
ALLURE_DIR = from_root('tests', '.reports', 'allure-report')
TRACE_FILE_DIR = from_root('tests', '.reports', 'trace.zip')
ALLURE_ENVIRONMENT_PROPERTIES_FILE_DIR = from_root('tests', '.reports', 'allure-report', 'environment.properties')

BROWSER_OPTIONS = {
    "viewport": {'width': 1640, "height": 800},
    "geolocation": {"latitude": 55.7, "longitude": 37.6},
    "permissions": ["geolocation"],
    "timezone_id": "Europe/Moscow"
}

DEFAULT_TIMEOUT = 10_000
IS_CONSOLE_HANDLER = False
IS_DIALOG_HANDLER = False
