import requests
import pytest
import allure
from methdods.order_methods import OrderMethods
from data import OrderData
@allure.feature("Заказ")
class TestCourier:
    @allure.step("Проверка успешного создания заказа")
    @pytest.mark.parametrize("order_data",OrderData.order_data)
    def test_create_order_created_successfully(self,order_data):
        order = OrderMethods()
        result = order.create_order_return_status_code_response_body(order_data)
        assert result["status_code"] == 201
        assert result.get("response_body", {}).get("track") is not None
        assert isinstance(result["response_body"]["track"],int)
    @allure.step("Проверка получения списка заказов")
    def test_get_order_list_successful(self):
        order = OrderMethods()
        result = order.get_order_list()
        assert result["response_body"] is not None