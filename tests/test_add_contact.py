import random

from faker import Faker

from models.contact import Contact                              # импортирует класс Contact для хранения данных контакта
from pages.add_contact_page import ContactPage                   # импортирует класс ContactPage для работы с формой

fake = Faker()
def test_add_contact_success_all_fields(authenticated_driver):  # тест успешного добавления контакта со всеми полями
    contact_page = ContactPage(authenticated_driver)            # создаёт объект страницы с авторизованным браузером
    random_suffix = random.randint(1, 1000000)

    # contact = Contact(                                           # создаёт объект контакта с тестовыми данными
    #     "Anna",                                                  # имя
    #     "Ansolis",                                               # фамилия
    #     f"05034{random_suffix}",                                           # телефон
    #     f"test_anna_{random_suffix}@gmail.com",                                    # email
    #     "TelAviv",                                               # адрес
    #     "QA"                                                     # описание
    # )

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone=f"05012{random_suffix}",
        email=fake.email(),
        address=fake.street_address(),
        description=fake.sentence(nb_words=5)
    )

    print(random_suffix)

    contact_page.open_contact_form()                             # открывает форму добавления контакта
    contact_page.fill_contact_form(contact)                      # заполняет форму данными объекта contact
    contact_page.submit_contact()                                # отправляет форму добавления контакта

    assert contact_page.contact_card_visible(contact.phone)


def test_add_contact_success_req_fields(authenticated_driver):
    contact_page = ContactPage(authenticated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        "Anna",
        "Ansolis",
        f"05012{random_suffix}",
        f"test_anna_{random_suffix}@gmail.com",
        "TelAviv",
        ""
    )

    print(random_suffix)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)