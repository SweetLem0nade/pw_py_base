import os
from pathlib import Path

from dotenv import load_dotenv
from from_root import from_root

# Load environment variables from .env file if it exists
env_path = Path(".env")
if env_path.is_file():
    load_dotenv(dotenv_path=env_path)

# Browser
CRYPTOPRO_EXTENTION_PATH = os.getenv(
    "CRYPTOPRO_EXTENTION_PATH",
    from_root("data", "files", "extensions", "1.2.13_0").__str__(),
)
IS_HEADLESS = os.getenv("HEADLESS", "False")
BROWSER_TYPE = os.getenv("BROWSER_TYPE", ["chromium"])
BROWSER_ARGS = os.getenv(
    "BROWSER_ARGS",
    [
        "--disable-popup-blocking",
        "--ignore-certificate-errors",
        "--disable-translate",
        "--disable-automation",
        "--disable-notifications",
        "--disable-blink-features=AutomationControlled",
        f"--disable-extensions-except={CRYPTOPRO_EXTENTION_PATH}",
        f"--load-extension={CRYPTOPRO_EXTENTION_PATH}",
        "--enable-extensions",
        "--disable-background-networking",
        "--disable-component-extensions-with-background-pages--extensions-on-chrome-urls",
        "--show-component-extension-options",
        "--enable-extension-activity-logging",
        "--silent-debugger-extension-api",
    ],
)
BROWSER_OPTIONS = os.getenv(
    "BROWSER_OPTIONS",
    {
        "viewport": {"width": 1900, "height": 1000},
        "geolocation": {"latitude": 55.7, "longitude": 37.6},
        "permissions": ["geolocation"],
        "timezone_id": "Europe/Moscow",
        "locale": "ru-RU",
    },
)

# Timeout
TIMEOUT = os.getenv("TIMEOUT", 15_000)
NAVIGATION_TIMEOUT = os.getenv("NAVIGATION_TIMEOUT", 30_000)

# Allure
REPORTS_DIR = os.getenv("REPORTS_DIR", from_root(".reports").__str__())
ALLURE_DIR = os.getenv("ALLURE_DIR", from_root(".reports", "allure-report").__str__())
ALLURE_ENV_FILE_DIR = os.getenv(
    "ALLURE_ENV_FILE_DIR",
    from_root(".reports", "allure-report", "environment.properties").__str__(),
)
TRACE_FILE_DIR = os.getenv("TRACE_FILE_DIR", from_root(".reports", "trace.zip").__str__())

# URLs
DEVELOP_CORP_URL = "https://platform223-develop-corp-corp.roseltorg.tech/#procedures/all"
MASTER_CORP_URL = "https://platform223-master-corp.roseltorg.tech/#procedures/all"
DEVELOP_AUTH_BY_BO_TO_CORP_URL = "https://platform223-develop-corp-corp.roseltorg.tech/#auth/bo"
MASTER_AUTH_BY_BO_TO_CORP_URL = "https://platform223-master-corp.roseltorg.tech/#auth/bo"
DEVELOP_AUTH_BY_ELK_TO_CORP_URL = "https://client-cabinet-elk-dev.roseltorg.tech/oauth?response_type=redirect&redirect_uri=https%3A%2F%2Fplatform223-develop-corp-corp.roseltorg.tech%2F%23procedures%2Fall&login_types=esia,password,signature"
MASTER_AUTH_BY_ELK_TO_CORP_URL = "https://client-cabinet-elk-master.roseltorg.tech/oauth?response_type=redirect&redirect_uri=https%3A%2F%2Fplatform223-master-corp.roseltorg.tech%2F%23procedures%2Fall&login_types=esia,password,signature"

BASE_CORP_URL = os.getenv("BASE_CORP_URL", MASTER_CORP_URL)
BASE_AUTH_ELK_CORP_URL = os.getenv("BASE_AUTH_ELK_CORP_URL", MASTER_AUTH_BY_ELK_TO_CORP_URL)
BASE_AUTH_BO_CORP_URL = os.getenv("BASE_CORP_BO_URL", MASTER_AUTH_BY_BO_TO_CORP_URL)
BASE_AUTH_ERUZ_CORP_URL = os.getenv("BASE_AUTH_ERUZ_CORP_URL", "https://esia-portal1.test.gosuslugi.ru/login/")
CUSTOM_URL = ""

STANDS = {
    "develop": {
        "corp_url": DEVELOP_CORP_URL,
        "auth_elk_url": DEVELOP_AUTH_BY_ELK_TO_CORP_URL,
        "auth_bo_url": DEVELOP_AUTH_BY_BO_TO_CORP_URL,
    },
    "master": {
        "corp_url": MASTER_CORP_URL,
        "auth_elk_url": MASTER_AUTH_BY_ELK_TO_CORP_URL,
        "auth_bo_url": MASTER_AUTH_BY_BO_TO_CORP_URL,
    },
}

# Get stand from environment variable
SELECTED_STAND = os.getenv("STAND", "master")

# Set base URLs based on selected stand
if SELECTED_STAND in STANDS:
    BASE_CORP_URL = os.getenv("BASE_CORP_URL", STANDS[SELECTED_STAND]["corp_url"])
    BASE_AUTH_ELK_CORP_URL = os.getenv("BASE_AUTH_ELK_CORP_URL", STANDS[SELECTED_STAND]["auth_elk_url"])
    BASE_AUTH_BO_CORP_URL = os.getenv("BASE_CORP_BO_URL", STANDS[SELECTED_STAND]["auth_bo_url"])
else:
    # Fallback to master if invalid stand specified
    BASE_CORP_URL = os.getenv("BASE_CORP_URL", MASTER_CORP_URL)
    BASE_AUTH_ELK_CORP_URL = os.getenv("BASE_AUTH_ELK_CORP_URL", MASTER_AUTH_BY_ELK_TO_CORP_URL)
    BASE_AUTH_BO_CORP_URL = os.getenv("BASE_CORP_BO_URL", MASTER_AUTH_BY_BO_TO_CORP_URL)

# Stand data
CORP_PAGE_TITLE = "Корпоративные закупки и закупки субъектов 223-ФЗ (включая МСП) от ЭТП «Росэлторг»"
IRAO_PAGE_TITLE = "Закупки Интер РАО"
BASE_STAND_PAGE_TITLE = os.getenv("BASE_STAND_PAGE_TITLE", CORP_PAGE_TITLE)

# Test data
NOTICE_FILE = from_root("data", "files", "attachments", "документация закупки.docx").__str__()

# CSP sign title
SIGN_CERTIFICATE = "Тестовый Тест от 04.08"

# Global variables
PROCEDURE_NAME = ""
PROCEDURE_NUMBER = ""
ACTIVE_TAB = ""
