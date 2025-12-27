import allure
import requests
from data import BASE_URL, AUTH_URL,AUTH_DATA


class AuthMethods:
    @allure.step("Сохранение для объекта адреса метода авторизации и данных для запроса")
    def __init__(self):
        self.url = BASE_URL + AUTH_URL
        self.payload = AUTH_DATA

    @allure.step("Авторизация")
    def auth_user(self):
        response = requests.post(url=self.url, data=self.payload)
        return response.status_code, response.json()

    @allure.step("Передача данных пользователя, получение токена")
    def get_token_auth_user(self, auth_data):
        response = requests.post(url=self.url, data=auth_data)
        return "Bearer " + response.json()["token"]["access_token"]