import pytest
import allure
import random
from methods.auth_methods import AuthMethods
from data import AUTH_DATA
from methods.create_listing_methods import CreateListingMethods


@allure.title("Генервция кредов для регистрации")
@pytest.fixture
def email_generator():
    random_number_string = str(random.randint(1000, 9999))
    generated_email = "plrowl_" + random_number_string + "@example.ru"
    return generated_email

@allure.title("Авторизация и возврат токена")
@pytest.fixture
def get_auth_token():
    method = AuthMethods()
    return method.get_token_auth_user(AUTH_DATA)


@allure.title("Авторизация, создание объявления, возврат токена и id объявления")
@pytest.fixture
def get_auth_token_and_order_id(get_auth_token):
    method = CreateListingMethods(auth_token=get_auth_token, order_category="Книги")
    order_id = method.get_new_order_id()
    return get_auth_token, order_id
