from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_delete_all_vera_gorban(authenticated_driver):
    driver = authenticated_driver                                              # получает авторизованный браузер
    wait = WebDriverWait(driver, 10)                                            # максимальное ожидание 10 секунд
    driver.get("https://telranedu.pages.dev/contacts")                          # открывает страницу контактов

    card_xpath = "//div[contains(@class,'contact-item_card')][.//h2[normalize-space(.)='Vera']]"  # карточки Vera слева
    name_xpath = "//div[contains(@class,'contact-item-detailed_card')]//h2"     # полное имя в подробной карточке
    remove_xpath = "//button[normalize-space(.)='Remove']"                      # кнопка удаления контакта

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[class*='contact-item_card']")))  # ждёт загрузки списка
    index = 0                                                                   # индекс проверяемого контакта
    deleted = 0                                                                 # количество удалённых контактов

    while True:
        contacts = driver.find_elements(By.XPATH, card_xpath)                   # получает актуальный список Vera
        if index >= len(contacts):                                               # проверяет, все ли Vera просмотрены
            break                                                               # завершает цикл

        contacts[index].click()                                                  # открывает очередную карточку Vera
        wait.until(EC.url_matches(r"/contacts/\d+$"))                            # ждёт открытия подробной страницы
        full_name = wait.until(EC.visibility_of_element_located((By.XPATH, name_xpath))).text.strip()  # получает полное имя

        if " ".join(full_name.split()) == "Vera Gorban":                          # проверяет точное имя и фамилию
            count = len(contacts)                                                # запоминает количество Vera
            wait.until(EC.element_to_be_clickable((By.XPATH, remove_xpath))).click()  # нажимает Remove
            wait.until(EC.url_to_be("https://telranedu.pages.dev/contacts"))      # ждёт возврата к списку
            wait.until(lambda d: len(d.find_elements(By.XPATH, card_xpath)) < count)  # ждёт обновления списка
            deleted += 1                                                        # увеличивает счётчик удалений
        else:
            index += 1                                                          # пропускает Vera с другой фамилией

    assert index == len(driver.find_elements(By.XPATH, card_xpath))              # проверяет, что все оставшиеся Vera просмотрены
    print(f"Удалено контактов Vera Gorban: {deleted}")                           # выводит результат