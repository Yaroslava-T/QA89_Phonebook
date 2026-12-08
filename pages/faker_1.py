from faker import Faker

fake = Faker()

print(fake.first_name())
print(fake.last_name())
print(fake.email())
print(fake.address())
print(fake.phone_number())
print(fake.sentence())
print(fake.email())
print(fake.unique.email())
print(fake.description())