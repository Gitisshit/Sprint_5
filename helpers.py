from faker import Faker


def fake_email(): # генерация рандомного email
    fake = Faker()
    return fake.email()

def fake_password(): # генерация рандомного пароля
    fake = Faker()
    return fake.password()
