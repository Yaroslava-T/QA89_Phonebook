from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class ContactPage:
    ADD_NAV_LINK = (By.CSS_SELECTOR,"[href='/add']")
    NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Name']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Last Name']")
    PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Phone']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='email']")
    ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Address']")
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, "input[placeholder='description']")
    SAVE_BTN = (By.XPATH, "//button[b[text()='Save']]")

    def __init__(self, driver): #__init__ (initialize - инициализировать) — это специальный метод Python, который автоматически вызывается при создании объекта класса.
        self.driver = driver  # сохраняет объект браузера внутри класса

    def open_contact_form(self):  # метод для открытия формы добавления контакта
        self.driver.find_element(*self.ADD_NAV_LINK).click()  # находит ссылку Add и нажимает на неё

    def fill_name(self, name):
        self.driver.find_element(*self.NAME_INPUT).clear()  # находит поле Name и очищает его
        self.driver.find_element(*self.NAME_INPUT).send_keys(name)  # вводит имя в поле Name

    def fill_last_name(self, last_name):
        self.driver.find_element(*self.LAST_NAME_INPUT).clear()  # находит поле Last Name и очищает его
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(last_name)  # вводит фамилию

    def fill_phone(self, phone):
        self.driver.find_element(*self.PHONE_INPUT).clear()  # находит поле Phone и очищает его
        self.driver.find_element(*self.PHONE_INPUT).send_keys(phone)  # вводит номер телефона

    def fill_email(self, email):
        self.driver.find_element(*self.EMAIL_INPUT).clear()  # находит поле Email и очищает его
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)  # вводит email

    def fill_address(self, address):
        self.driver.find_element(*self.ADDRESS_INPUT).clear()  # находит поле Address и очищает его
        self.driver.find_element(*self.ADDRESS_INPUT).send_keys(address)  # вводит адрес

    def fill_description(self, description):
        self.driver.find_element(*self.DESCRIPTION_INPUT).clear()  # находит поле Description и очищает его
        self.driver.find_element(*self.DESCRIPTION_INPUT).send_keys(description)  # вводит описание

    # self — ссылка на текущий объект класса
    # *self.NAME_INPUT — распаковывает локатор на два аргумента: стратегию поиска и значение
    # find_element() — находит HTML-элемент на странице
    # clear() — очищает поле ввода
    # send_keys() — вводит переданное значение в поле
    # __init__ — настраивает новый объект.
    # self — ссылка на сам объект.
    # driver — переданный объект браузера.
    # self.driver = driver — сохраняет браузер, чтобы остальные методы класса могли его использовать.

    def fill_contact_form(self, contact):
        self.fill_name(contact.name)
        self.fill_last_name(contact.last_name)
        self.fill_phone(contact.phone)
        self.fill_email(contact.email)
        self.fill_address(contact.address)
        self.fill_description(contact.description)

    def submit_contact(self):
        self.driver.find_element(*self.SAVE_BTN).click()

    def contact_card_visible(self, phone):
        locator = (By.XPATH, f"//h3[text()='{phone}']")
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.presence_of_element_located(locator))
        return element.is_displayed()

    def open_card_details(self, phone):
        card = self.driver.find_element(By.XPATH, f"//h3[text()='{phone}']/..")
        card.click()








