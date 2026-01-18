import requests
import pytest
import allure
import json
from data import RandomGenerator
import urls
class CourierMethods:
    @allure.step("Зарегистрировать курьера и вернуть логин и пароль")
    def register_new_courier_and_return_login_password(self,length, missing_field = None):
        login_pass = []
        login = RandomGenerator.generate_random_string(length)
        password = RandomGenerator.generate_random_string(length)
        firstName = RandomGenerator.generate_random_string(length)
        payload = {}
        if missing_field != "login":
            payload["login"] = login
        if missing_field != "password":
            payload["password"] = password
        payload["firstName"] = firstName
        response = requests.post(urls.COURIER_API, data=payload)
        if response.status_code == 201:
            login_pass.append(login)
            login_pass.append(password)
            login_pass.append(firstName)
        result = {"courier_credentials": login_pass,
                  "status_code": response.status_code, 
                  "response_body":response.json() if response.content else None}
        return result
    @allure.step("Зарегистрировать курьера с заданным логином и паролем и вернуть статус код ответа")
    def register_with_given_credentials(self,register_data):
        try:
            print(register_data['login'])
            print(register_data['password'])
            print(register_data['firstName'])
        except(TypeError,KeyError) as e:
            print(f'Произошла ошибка {type(e).__name__}. register_data должен быть словарем с ключами login, password, firstName')
        payload = {
            "login": register_data['login'],
            "password": register_data['password'],
            "firstName": register_data['firstName']
        }
        response = requests.post(urls.COURIER_API, data=payload)
        return response.status_code
    @allure.step("Залогиниться в системе")
    def login_with_given_credentials(self, login_data, missing_field = None):
        payload = {}
        if missing_field != "login":
            payload["login"] = login_data["login"]
        if missing_field != "password":
            payload["password"] = login_data["password"]
        response = requests.post(urls.LOGIN_API, data=payload)
        result = {"status_code": response.status_code, 
                  "response_body":response.json()}
        return result