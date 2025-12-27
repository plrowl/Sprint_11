import requests
import allure

from data import BASE_URL, REGISTER_URL

class RegisterMethods:
    @allure.step("Генерация адреса метода регистрации и данных")
    def __init__(self, email_string):
        self.url = BASE_URL + REGISTER_URL
        self.payload = {"email": email_string,
                        "password": email_string,
                        "submitPassword": email_string}

    @allure.step("Отправка POST-запроса на регистрацию с сгенерированными при создании объекта данными")
    def register_new_user(self):
        response = requests.post(url = self.url, data = self.payload)
        return response.status_code, response.json()
