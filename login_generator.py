import string
import random

def generate_random_string(length = 5):
    characters = string.ascii_letters 
    random_string = ''.join(random.choice(characters) for i in range(length))
    return random_string

def generate_login():
    name = generate_random_string()
    surname = generate_random_string()
    domain = '@yandex.ru'
    digits = str(random.randint(0, 999))
    return name + '_' + surname + '_' + digits + domain

def generate_password(length):
    characters = string.ascii_letters + string.digits 
    passwd = ''.join(random.choice(characters) for i in range(length))
    return passwd