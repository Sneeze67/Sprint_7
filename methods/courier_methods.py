import requests
import pytest
import allure
import json
import urls
class CourierMethods:
    @allure.step("Зарегистрировать курьера с заданным логином и паролем и вернуть статус код ответа")
    def register_with_given_credentials(self,register_data):
        payload = register_data
        response = requests.post(urls.COURIER_API, data=payload)
        result = {"status_code": response.status_code,
                  "response_body":response.json() if response.content else None}
        return result
    @allure.step("Залогиниться в системе")
    def login_with_given_credentials(self, login_data):
        payload = login_data
        response = requests.post(urls.LOGIN_API, data=payload)
        result = {"status_code": response.status_code, 
                  "response_body":response.json()}
        return result