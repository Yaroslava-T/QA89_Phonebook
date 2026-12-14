import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
class ContactsPage(BasePage):
    CONTACTS_NAV_LINK = (By.CSS_SELECTOR,"[href='/contacts']")
    CONTACT_CARDS = (By.CLASS_NAME,"contact-item_card__2SOIM")
    EDIT_BTN = (By.XPATH,"//button[text()='Edit']")
    EDIT_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Name']")
    EDIT_LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Last Name']")
    EDIT_PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Phone']")
    EDIT_EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='email']")
    EDIT_ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Address']")
    EDIT_DESC_INPUT = (By.CSS_SELECTOR, "input[placeholder='desc']")
    EDIT_SAVE_BTN = (By.XPATH, "//button[text()='Save']")
    REMOVE_BTN = (By.XPATH, "//button[text()='Remove']")

    def open_contacts_page(self):
        self.click(self.CONTACTS_NAV_LINK)
        WebDriverWait(self.driver, 5).until(
            expected_conditions.url_contains("/contacts")
        )

    def contact_card_count(self,phone):
        return len(self.driver.find_elements(By.XPATH,f"//h3[text()='{phone}']"))

    #for count after delete
    def total_contact_card_count(self):
        return len(self.driver.find_elements(*self.CONTACT_CARDS))      # знак * делает распаковку кортежа

    def contact_card_visible(self,phone):
        locator = (By.XPATH,f"//h3[text()='{phone}']")
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.presence_of_element_located(locator)
        )
        return element.is_displayed()

    def open_contact_details(self,phone):
        locator = (By.XPATH,f"//h3[text()='{phone}']")
        #locator = (By.XPATH, f"//h3[text()='{phone}']/..") Anton

        self.click(locator)

    def open_edit_mode(self):
        self.click(self.EDIT_BTN)

    def set_edit_fill(self,locator,value):
        self.fill(locator,value)

    def submit_edit_mode(self):
        self.click(self.EDIT_SAVE_BTN)
        time.sleep(1)

    def contact_name_for_phone(self,phone):
        card  = self.driver.find_element(By.XPATH,f"//h3[text()='{phone}']/..")
        return card.find_element(By.TAG_NAME,"h2").text

    def remove_current_contact(self):  # метод удаления текущего контакта
        count_before = self.total_contact_card_count()  # подсчитывает количество контактов до удаления
        self.click(self.REMOVE_BTN)  # нажимает кнопку Remove
        WebDriverWait(self.driver, 10).until(  # ожидает изменения количества контактов максимум 5 секунд
            lambda driver: self.total_contact_card_count() == count_before - 1         # проверяет, что контактов стало на один меньше
        )   #lambda — это короткая анонимная функция в Python, которую можно записать в одну строку без def. Ниже пример:
        # def add(a, b):  # обычная функция сложения двух чисел
        #     return a + b  # возвращает сумму
        # add = lambda a, b: a + b  # та же функция, записанная в одну строку

        # time.sleep(1)     # приостанавливает выполнение программы на 1 секунду

    def open_first_contact(self):   # метод для открытия первого контакта
        cards = self.driver.find_elements(*self.CONTACT_CARDS)   # находит все карточки контактов и сохраняет их в список
        first_card = cards[0]   # выбирает первый контакт из списка (индекс 0)
        first_card.click()      # нажимает на первую карточку и открывает контакт

    def remove_all_contacts(self):
        while self.total_contact_card_count()>0:
            self.open_first_contact()
            self.remove_current_contact()