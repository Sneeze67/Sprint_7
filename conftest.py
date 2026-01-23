import pytest
import string
import random
import requests
import urls
@pytest.fixture(scope='function')
def generate_random_register_string():
        letters = string.ascii_lowercase
        register_data = {"login":''.join(random.choice(letters) for i in range(10)),
                   "password": ''.join(random.choice(letters) for i in range(10)),
                   "firstName": ''.join(random.choice(letters) for i in range(10))}
        yield register_data
        try:
            r = requests.post(urls.LOGIN_API,data= register_data)
            id = r.json()["id"]
            requests.delete(f"{urls.COURIER_API}/{id}")
        except Exception as e:
              print(f"Ошибка при удалении курьера: {e}")
@pytest.fixture(scope='function')
def generate_random_register_string_no_deleting():
        letters = string.ascii_lowercase
        register_data = {"login":''.join(random.choice(letters) for i in range(10)),
                   "password": ''.join(random.choice(letters) for i in range(10)),
                   "firstName": ''.join(random.choice(letters) for i in range(10))}
        return register_data
