import requests
import pytest
import allure
from methods.courier_methods import CourierMethods
from data import CourierData




@allure.title("Курьер")
class TestCourier:
    @allure.step("Проверка успешного создания курьера")
    def test_create_courier_created_successfully_check_if_created(self,generate_random_register_string):
        courier = CourierMethods()
        register_data = generate_random_register_string
        result = courier.register_with_given_credentials(register_data)
        assert result["status_code"] == 201
    @allure.step("Проверка тела ответа при создании курьера")
    def test_create_courier_created_successfully_check_status_code(self,generate_random_register_string):
        courier = CourierMethods()
        register_data = generate_random_register_string
        result = courier.register_with_given_credentials(register_data)
        assert result["response_body"] == {"ok": True}
    @allure.step("Проверка ошибки при создании уже существующего курьера с такими же данными")
    def test_create_courier_with_same_credentials_unsuccessful_creation(self,generate_random_register_string):
        courier = CourierMethods()
        register_data = generate_random_register_string
        courier.register_with_given_credentials(register_data)
        result = courier.register_with_given_credentials(register_data)
        assert result["status_code"] == 409
        assert result.get("response_body", {}).get("message") == 'Этот логин уже используется. Попробуйте другой.'
    @allure.step("Проверка ошибки при создании курьера с тем же логином но другим паролем и именем")
    def test_create_courier_with_same_login_different_credentials_unsuccessful_creation(self,generate_random_register_string):
        courier = CourierMethods()
        register_data = generate_random_register_string
        courier.register_with_given_credentials(register_data)
        register_data["password"] = CourierData.existing_courier_changed["password"]
        register_data["firstName"] = CourierData.existing_courier_changed["firstName"]
        result = courier.register_with_given_credentials(register_data)
        assert result["status_code"] == 409
        assert result.get("response_body", {}).get("message") == 'Этот логин уже используется. Попробуйте другой.'
    @allure.step("Проверка ошибки при регистрации курьера с отсутствующим полем")
    @pytest.mark.parametrize("missing_field",CourierData.missing_fields)
    def test_create_courier_without_one_credential_return_error(self,generate_random_register_string_no_deleting,missing_field):
        courier = CourierMethods()
        register_data = generate_random_register_string_no_deleting
        del register_data[missing_field]
        result = courier.register_with_given_credentials(register_data)
        assert result["status_code"] == 400
        assert result.get("response_body", {}).get("message") == "Недостаточно данных для создания учетной записи"
    @allure.step("Успешно залогиниться в системе и проверить статус код ответа")
    def test_login_courier_successful_check_status_code(self, generate_random_register_string):
        courier = CourierMethods()
        register_data = generate_random_register_string
        courier.register_with_given_credentials(register_data)
        result = courier.login_with_given_credentials(register_data)
        assert result["status_code"] == 200 
    @allure.step("Успешно залогиниться в системе и проверить тело ответа")
    def test_login_courier_successful_check_response_body(self,generate_random_register_string):
        courier = CourierMethods()
        register_data = generate_random_register_string
        courier.register_with_given_credentials(register_data)
        result = courier.login_with_given_credentials(register_data)
        assert result["response_body"]["id"] is not None
    @allure.step("Проверка ошибки при логине курьера с отсутствующим полем")
    @pytest.mark.parametrize("missing_field",CourierData.missing_fields)
    def test_login_without_one_credential_return_error(self,generate_random_register_string, missing_field):
        courier = CourierMethods()
        register_data = generate_random_register_string
        courier.register_with_given_credentials(register_data)
        del register_data[missing_field]
        result = courier.login_with_given_credentials(register_data)
        assert result["status_code"] == 400
        assert result.get("response_body", {}).get("message")== "Недостаточно данных для входа"
    @allure.step("Проверить ошибку при логине несуществующего курьера")
    def test_login_courier_non_existent_unsuccessful(self,generate_random_register_string_no_deleting):
        courier = CourierMethods()
        login_data = generate_random_register_string_no_deleting
        result = courier.login_with_given_credentials(login_data)
        assert result["status_code"] == 404
        assert result.get("response_body", {}).get("message") == "Учетная запись не найдена"
    @allure.step("Проверить ошибку при логине с неправильным паролем")
    def test_login_wrong_password_unsuccessful(self,generate_random_register_string):
        courier = CourierMethods()
        register_data = generate_random_register_string
        courier.register_with_given_credentials(register_data)
        register_data["password"] = CourierData.existing_courier_changed["password"]
        result = courier.login_with_given_credentials(register_data)
        assert result["status_code"] == 404
        assert result.get("response_body", {}).get("message") == "Учетная запись не найдена"