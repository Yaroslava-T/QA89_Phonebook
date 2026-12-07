from models.contact import Contact                              # импортирует класс Contact для хранения данных контакта
from pages.add_contact_page import ContactPage                   # импортирует класс ContactPage для работы с формой

def test_add_contact_success_all_fields(authenticated_driver):  # тест успешного добавления контакта со всеми полями
    contact_page = ContactPage(authenticated_driver)            # создаёт объект страницы с авторизованным браузером
    contact = Contact(                                           # создаёт объект контакта с тестовыми данными
        "Anna",                                                  # имя
        "Ansolis",                                               # фамилия
        "01234567890",                                           # телефон
        "testanna@gmail.com",                                    # email
        "TelAviv",                                               # адрес
        "QA"                                                     # описание
    )
    contact_page.open_contact_form()                             # открывает форму добавления контакта
    contact_page.fill_contact_form(contact)                      # заполняет форму данными объекта contact
    contact_page.submit_contact()                                # отправляет форму добавления контакта

    assert contact_page.contact_card_visible(contact.phone)