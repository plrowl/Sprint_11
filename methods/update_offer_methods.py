import requests
from requests_toolbelt import MultipartEncoder
import allure
from data import BASE_URL, UPDATE_ORDER_URL


class UpdateOrderMethods:
    @allure.step("Сохранение для объекта url метода, токен, headers и payload")
    def __init__(self, auth_token, order_id, new_name):
        self.url = BASE_URL + UPDATE_ORDER_URL + str(order_id)
        self.auth_token = auth_token
        self.payload = MultipartEncoder(fields={
            "price": "0123456",
            "name": new_name,
            "category": "Книги",
            "condition": "Новый",
            "city": "Санкт-Петерубург",
            "description": "",
            "img1": None,
            "img2": None,
            "img3": None
        })
        self.headers = {"Authorization": self.auth_token, "Content-Type": self.payload.content_type}

    @allure.step("Отправка patch-запрос на изменение данных")
    def change_order(self):
        response = requests.patch(url=self.url, data=self.payload, headers=self.headers)
        return response.status_code, response.json()
