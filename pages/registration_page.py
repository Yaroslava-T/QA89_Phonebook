from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    REGISTRATION_NAV_LINK = (By.CSS_SELECTOR,"[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR,"input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR,"input[name='password']")
    REGISTRATION_BTN = (By.XPATH,"//button[text()='Registration']")
    SIGN_OUT_BTN = (By.XPATH,"//button[text()='Sign Out']")

    # def __init__(self, driver):
    #     self.driver = driver

    def open_registration_form(self):
        # self.driver.find_element(*self.REGISTRATION_NAV_LINK).click()     # ниже создаём универсальный метод
        self.click(self.REGISTRATION_NAV_LINK)

    def fill_email(self, email):
        # self.driver.find_element(*self.EMAIL_INPUT).clear()       # ниже создаём универсальный метод
        # self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)     # "manuel@gmail.com"
        self.fill(self.EMAIL_INPUT,email)

    def fill_password(self, password):
        # self.driver.find_element(*self.PASSWORD_INPUT).clear()        # ниже создаём универсальный метод
        # self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)    # Manuel12345$
        self.fill(self.PASSWORD_INPUT, password)

    def submit_registration(self):
        self.driver.find_element(*self.REGISTRATION_BTN).click()   # знак * делает распаковку кортежа. Для чего?

    def is_register(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutError:
            return False


        