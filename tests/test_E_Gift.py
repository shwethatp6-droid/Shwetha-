from time import sleep

from pages.Existing_user_login import Login
from pages.E_Gift import E_gift
from tests.base_test import BaseTest
from config.environment import Environment

class Test_E_Gift(BaseTest):
    def test_E_Gift(self):
        env = Environment('sapna')
        self.driver.get(env.get_base_url())
        login = Login(self.driver)
        sleep(2)
        gift=E_gift(self.driver)
        gift.gift_e()
        sleep(2)
        # gift.click.e_gift_cart()
        # gift.scroll_down()
        # gift.enter_message()
        # gift.enter_name()
        # gift.enter_email()
        # gift.enter_mobile()
        # gift.click_add_to_cart()



