import requests
import random
import string
import allure

class RandomGenerator:
    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string
class CourierData:
    existing_courier = {
    "login": "TestCourierCreationPleaseWork",
    "password": "1234",
    "firstName": "Maxim"}
    existing_courier_changed = {
    "login": "TestCourierCreationPleaseWork",
    "password": "abcdefgh",
    "firstName": "Slava"}
    non_existent_courier = {"login": "ThisCourierDoesNotExistISwear",
    "password": "1234"}
    missing_fields = ["login","password"]
class OrderData:
    order_data = [
        {"firstName": "Максим",
 "lastName": "Солодов",
 "address": "Крутая очень улица",
 "metroStation": 7,
 "phone": "+7 123 456 78 90",
 "rentTime": 13,
 "deliveryDate":"2025-01-17",
 "comment":"Важный комментарий",
 "color":["BLACK"]},

 {"firstName": "Артем",
 "lastName": "Васильев",
 "address": "Не самая крутая улица",
 "metroStation": 3,
 "phone": "+7 098 765 43 21",
 "rentTime": 22,
 "deliveryDate":"2026-02-14",
 "comment":"Очень важный комментарий",
 "color":["GREY"]},

 {"firstName": "Кирилл",
 "lastName": "Кириллов",
 "address": "Самая крутая улица",
 "metroStation": 4,
 "phone": "+7 911 665 35 49",
 "rentTime": 14,
 "deliveryDate":"2026-03-15",
 "comment":"Неважный комментарий"},

{"firstName": "Том",
 "lastName": "Джерри",
 "address": "Дом",
 "metroStation": 7,
 "phone": "+7 961 282 38 31",
 "rentTime": 11,
 "deliveryDate":"2026-03-15",
 "comment":"Совсем неважный комментарий",
 "color":['BLACK','GREY']}
    ]