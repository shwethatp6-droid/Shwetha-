import pytest

from pages import Existing_user_login
from pages.Existing_user_login import Login
from tests.base_test import BaseTest
from config.environment import Environment


class Test_Login(BaseTest):
    def test_login_Sapana(self):
        env = Environment('sapna')
        base_url=env.get_base_url()

        log=Login(self.driver)
        log.navigate_to(base_url)

        log.click_account()
        log.click_existing_user()
        log.enter_email()
        log.enter_password()
        log.click_continue_()





