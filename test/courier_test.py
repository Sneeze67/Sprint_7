import requests
import pytest
import allure
from methods.courier_methods import CourierMethods
from data import CourierData




@allure.feature("Курьер")
class TestCourier:
    @allure.step("Проверка успешного создания курьера")
    def test_create_courier_created_successfully_check_if_created(self):
        courier = CourierMethods()
        result = courier.register_new_courier_and_return_login_password(10)
        assert len(result["courier_credentials"]) != 0
    @allure.step("Проверка статус кода при создании курьера ")
    def test_create_courier_created_successfully_check_status_code(self):
        courier = CourierMethods()
        result = courier.register_new_courier_and_return_login_password(10)
        assert result["status_code"] == 201
    @allure.step("Проверка тела ответа при создании курьера")
    def test_create_courier_created_successfully_check_status_code(self):
        courier = CourierMethods()
        result = courier.register_new_courier_and_return_login_password(10)
        assert result["response_body"] == {"ok": True}
    @allure.step("Проверка ошибки при создании уже существующего курьера с такими же данными")
    def test_create_courier_with_same_credentials_unsuccessful_creation(self):
        courier = CourierMethods()
        assert courier.register_with_given_credentials(CourierData.existing_courier) == 409
    @allure.step("Проверка ошибки при создании курьера с тем же логином но другим паролем и именем")
    def test_create_courier_with_same_login_different_credentials_unsuccessful_creation(self):
        courier = CourierMethods()
        assert courier.register_with_given_credentials(CourierData.existing_courier_changed) == 409
    @allure.step("Проверка ошибки при регистрации курьера с отсутствующим полем")
    @pytest.mark.parametrize("missing_field",CourierData.missing_fields)
    def test_create_courier_without_one_credential_return_error(self, missing_field):
        courier = CourierMethods()
        result = courier.register_new_courier_and_return_login_password(10,missing_field)
        assert result["status_code"] == 400
    @allure.step("Успешно залогиниться в системе и проверить статус код ответа")
    def test_login_courier_successful_check_status_code(self):
        courier = CourierMethods()
        result = courier.login_with_given_credentials(CourierData.existing_courier)
        assert result["status_code"] == 200 
    @allure.step("Успешно залогиниться в системе и проверить тело ответа")
    def test_login_courier_successful_check_response_body(self):
        courier = CourierMethods()
        result = courier.login_with_given_credentials(CourierData.existing_courier)
        assert result["response_body"] == {"id": 680978}
    @allure.step("Проверка ошибки при логине курьера с отсутствующим полем")
    @pytest.mark.parametrize("missing_field",CourierData.missing_fields)
    def test_login_without_one_credential_return_error(self, missing_field):
        courier = CourierMethods()
        result = courier.login_with_given_credentials(CourierData.existing_courier,missing_field)
        assert result["status_code"] == 400
    @allure.step("Проверить ошибку при логине несуществующего курьера")
    def test_login_courier_non_existent_unsuccessful(self):
        courier = CourierMethods()
        result = courier.login_with_given_credentials(CourierData.non_existent_courier)
        assert result["status_code"] == 404
    @allure.step("Проверить ошибку при логине с неправильным паролем")
    def test_login_wrong_password_unsuccessful(self):
        courier = CourierMethods()
        result = courier.login_with_given_credentials(CourierData.existing_courier_changed)
        assert result["status_code"] == 404