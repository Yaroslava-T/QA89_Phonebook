import pytest                                          # импортирует pytest для работы с фикстурами и тестами
from selenium import webdriver                         # импортирует WebDriver для управления браузером

from pages.login_page import LoginPage                  # импортирует класс LoginPage для работы со страницей авторизации
from tests.test_login import VALID_EMAIL, VALID_PASSWORD  # импортирует данные для входа из файла test_login.py

@pytest.fixture                                        # объявляет фикстуру для подготовки и закрытия браузера
def driver():
    driver = webdriver.Chrome()                        # запускает браузер Chrome
    driver.implicitly_wait(10)                         # ждёт до 10 секунд появления элементов при поиске
    driver.maximize_window()                           # разворачивает окно браузера
    driver.get("https://telranedu.pages.dev/home")     # открывает главную страницу сайта
    yield driver                                       # передаёт браузер тесту и приостанавливает фикстуру
    driver.quit()                                      # закрывает браузер после завершения теста

# @pytest.fixture                                        # объявляет фикстуру для авторизации пользователя
# def authenticated_driver(driver):                      # получает браузер из фикстуры driver
#     login_page = LoginPage(driver)                     # создаёт объект страницы LoginPage
#     login_page.open_login_form()                       # открывает форму авторизации
#     login_page.fill_email(VALID_EMAIL)                 # вводит корректный email
#     login_page.fill_password(VALID_PASSWORD)           # вводит корректный пароль
#     login_page.submit_login()                          # нажимает кнопку Login
#     return driver                                      # передаёт авторизованный браузер тесту


# использовать для test_delete_contact_draft
@pytest.fixture
def authenticated_driver(driver):
    login_page = LoginPage(driver)                                  # создаёт объект страницы авторизации
    login_page.open_login_form()                                    # открывает форму Login
    login_page.fill_email(VALID_EMAIL)                              # вводит email из test_login.py
    login_page.fill_password(VALID_PASSWORD)                        # вводит пароль из test_login.py
    login_page.submit_login()                                       # нажимает Login и запускает процесс авторизации
    assert login_page.is_logged_in(), "Авторизация не выполнена"     # дожидается появления Sign Out и проверяет успешный вход
    return driver                                                   # возвращает авторизованный браузер / передаёт его тесту