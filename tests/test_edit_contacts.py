from faker import Faker
from models.contact import Contact
from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage

fake = Faker()
def test_edit_contact_name_update(authenticated_driver):
    contact_page = ContactPage(authenticated_driver)
    contacts_page = ContactsPage(authenticated_driver)

    contact_example = Contact(
        name=fake.name(),
        last_name=fake.last_name(),
        phone=fake.unique.numerify("05########"),
        email=fake.unique.email(),
        address=fake.address(),
        description=fake.sentence(nb_words=5)
    )


    contact_page.create_contact(contact_example)
    new_name = fake.first_name()

    contacts_page.open_contact_details(contact_example.phone)
    contacts_page.open_edit_mode()
    contacts_page.set_edit_fill(contacts_page.EDIT_NAME_INPUT, new_name)
    contacts_page.submit_edit_mode()

    assert contacts_page.contact_name_for_phone(contact_example.phone) == new_name