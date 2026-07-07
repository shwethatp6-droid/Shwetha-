from time import sleep

from pages.search_books import Search
from pages.Existing_user_login import Login
from tests.base_test import BaseTest
from config.environment import Environment

class Test_Search_Page(BaseTest):
    def test_search_page(self):
        env = Environment('sapna')
        self.driver.get(env.get_base_url())
        login = Login(self.driver)
        sleep(2)
        login = Login(self.driver)
        sleep(2)
        s = Search(self.driver)
        s.Search()
        sleep(2)