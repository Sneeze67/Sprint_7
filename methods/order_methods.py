import requests
import pytest
import allure
import urls
class OrderMethods:
    @allure.step("Создать заказ и вернуть код и тело ответа")
    def create_order_return_status_code_response_body(self,order_data):
        payload=order_data
        print(payload)
        response = requests.post(urls.ORDER_API, data=payload)
        result = {"status_code": response.status_code, 
                  "response_body":response.json() if response.content else None}
        return result
    @allure.step("Получить список заказов")
    def get_order_list(self):
        response = requests.post(urls.ORDER_API)
        result = {"status_code": response.status_code, 
                  "response_body":response.json() if response.content else None}
        return result