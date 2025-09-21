import os
import shutil
import signal
import time

import glamor as allure
import pytest
from from_root import from_root
from playwright.sync_api import sync_playwright

import settings


@pytest.fixture(scope="session")
@allure.title.setup("Инициализация экземпляра Playwright")
@allure.title.teardown("Удаление экземпляра Playwright")
def get_playwright():
    """
    Фикстура сессии для создания единственного экземпляра Playwright.
    """
    with sync_playwright() as playwright:
        yield playwright


def cleanup_profile(profile_path, max_retries=3, retry_delay=1):
    """
    Вспомогательная функция для надежного удаления профиля браузера.
    Обрабатывает ошибки доступа и блокировок файлов.
    Возвращает True, если очистка прошла успешно, False - если нет.
    """
    for attempt in range(max_retries):
        try:
            if os.path.exists(profile_path):
                shutil.rmtree(profile_path, ignore_errors=True)
                print(f"✅ Профиль успешно очищен: {profile_path}")
                return True
            else:
                # Если папки нет — это не ошибка, просто нечего чистить
                print(f"ℹ️ Папка профиля не существует, нечего очищать: {profile_path}")
                return True
        except Exception as e:
            print(f"⚠️ Попытка {attempt + 1}/{max_retries} не удалась: {e}")
            if attempt < max_retries - 1:
                time.sleep(retry_delay)
            else:
                print(f"❌ Критическая ошибка: не удалось очистить профиль {profile_path} после {max_retries} попыток")
                return False
    return False


@pytest.fixture(scope="function", autouse=True)
def cleanup_browser_profile_before_test():
    """
    Фикстура, которая автоматически очищает профиль браузера ПЕРЕД каждым тестом.
    Это гарантирует, что каждый тест начинается с абсолютно чистого состояния.
    """
    chromium_profile_path = from_root("data", "chrome_profile")
    cleanup_profile(chromium_profile_path)
    yield


@pytest.fixture(scope="function", params=settings.BROWSER_TYPE, ids=settings.BROWSER_TYPE)
@allure.title.setup("Создание браузера, контекста, запуск trace")
@allure.title.teardown("Закрытие браузера, удаление контекста, остановка trace")
def get_browser_page(get_playwright, request):
    """
    Основная фикстура для создания браузера и страницы.
    Поддерживает несколько типов браузеров через параметризацию.
    Для Chromium использует persistent context с заранее подготовленным профилем.
    """
    browser_type = request.param
    headless = settings.IS_HEADLESS == "True"
    chromium_profile_path = from_root("data", "chrome_profile")

    browser_instance = None
    context = None
    page = None

    try:
        if browser_type == "chromium":
            # ЗАПУСКАЕМ persistent_context с предварительно настроенным профилем (с расширением)
            # Папка профиля была очищена фикстурой cleanup_browser_profile_before_test и создается заново здесь
            browser_instance = get_playwright.chromium.launch_persistent_context(
                user_data_dir=chromium_profile_path,
                headless=headless,
                args=settings.BROWSER_ARGS,
                **settings.BROWSER_OPTIONS,
            )
            context = browser_instance
            # Используем первую страницу контекста или создаем новую
            page = context.pages[0] if context.pages else context.new_page()

        elif browser_type == "firefox":
            # Для Firefox и WebKit используем стандартную логику запуска
            browser_instance = get_playwright.firefox.launch(headless=headless)
            context = browser_instance.new_context(base_url=settings.BASE_CORP_URL)
            page = context.new_page()

        elif browser_type == "webkit":
            browser_instance = get_playwright.webkit.launch(headless=headless)
            context = browser_instance.new_context(base_url=settings.BASE_CORP_URL)
            page = context.new_page()

        else:
            pytest.fail(f"⚠️ Неподдерживаемый тип браузера: {browser_type}")

        # Устанавливаем общие таймауты и начинаем трассировку
        context.set_default_timeout(settings.TIMEOUT)
        context.set_default_navigation_timeout(settings.NAVIGATION_TIMEOUT)
        context.tracing.start(screenshots=True, snapshots=True, sources=True)

        # Передаем страницу тестовой функции
        yield page

    except Exception as e:
        # Логируем ошибку создания браузера/контекста
        print(f"❌ Ошибка при инициализации браузера {browser_type}: {e}")
        pytest.fail(f"Ошибка при инициализации браузера {browser_type}: {e}")

    finally:
        # БЛОК ГАРАНТИРОВАННОЙ ОЧИСТКИ РЕСУРСОВ
        try:
            if context and hasattr(context, "tracing"):
                # Извлекаем чистое имя теста (до квадратных скобок)
                full_name = request.node.name
                base_test_name = full_name.split("[")[0] if "[" in full_name else full_name

                # Создаем путь
                trace_dir = os.path.dirname(settings.TRACE_FILE_DIR)
                trace_filename = f"trace_{browser_type}_{base_test_name}.zip"
                trace_file_path = os.path.join(trace_dir, trace_filename)

                # Гарантируем, что директория существует
                os.makedirs(trace_dir, exist_ok=True)

                # Сохраняем trace
                context.tracing.stop(path=trace_file_path)
                request.node.trace_file_path = trace_file_path
                print(f"✅ Trace сохранен: {trace_file_path}")

        except Exception as e:
            print(f"⚠️ Не удалось сохранить trace: {e}")

        # Закрываем ресурсы в правильном порядке
        try:
            if page and not page.is_closed():
                page.close()
        except Exception as e:
            print(f"⚠️ Ошибка при закрытии страницы: {e}")

        try:
            # Для Chromium browser_instance - persistent_context
            if browser_type == "chromium":
                if browser_instance:
                    browser_instance.close()
            else:
                # Для Firefox/WebKit закрываем контекст и браузер отдельно
                if context:
                    context.close()
                if browser_instance:
                    browser_instance.close()
        except Exception as e:
            print(f"⚠️ Ошибка при закрытии браузера/контекста: {e}")


@pytest.fixture(scope="session", autouse=True)
def register_emergency_cleanup_only():
    """
    Только для аварийных ситуаций (Ctrl+C, kill сигналы)
    Не будет работать при остановке тестов через Pycharm из интерфейса или через Ctrl+F2
    """
    chromium_profile_path = from_root("data", "chrome_profile")

    def emergency_cleanup():
        """Только для настоящих аварийных ситуаций"""
        print("\n🛑 Аварийное завершение! Выполняю очистку профиля...")
        cleanup_profile(chromium_profile_path, max_retries=3, retry_delay=1)

    # Регистрируем ТОЛЬКО для сигналов прерывания
    signal.signal(signal.SIGINT, lambda s, f: emergency_cleanup())
    signal.signal(signal.SIGTERM, lambda s, f: emergency_cleanup())

    yield
