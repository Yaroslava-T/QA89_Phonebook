from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:                                      # базовый класс для работы со страницами сайта
    def __init__(self, driver:WebDriver):                       # вызывается при создании объекта класса
        self.driver = driver                          # сохраняет браузер внутри объекта
    def find(self, locator):                          # метод поиска элемента по локатору
        return self.driver.find_element(*locator)     # находит элемент и возвращает его

    def click(self, locator):                         # метод нажатия на элемент
        self.find(locator).click()                    # находит элемент и нажимает на него

    def fill(self, locator, value):                    # метод заполнения поля ввода
        self.find(locator).clear()                    # очищает поле
        self.find(locator).send_keys(value)           # вводит переданное значение


    def get_alert_text(self):
        alert = WebDriverWait(self.driver, 5).until(
            expected_conditions.alert_is_present()
        )

        return alert.text

    def accept_alert(self):
        self.driver.switch_to.alert.accept()