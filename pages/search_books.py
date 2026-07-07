from time import sleep
from pages.base_page import BasePage
class Search(BasePage):
    search_bar=("id","keyword")
    search_button=("xpath","//button[@type='submit']")
    def __init__(self,driver):
        super().__init__(driver)


    # def enter_search_bar(self):
    #     self.send_keys(self.search_bar, "IAS English")
    #
    # def click_search_button(self):
    #     self.click(self.search_button)
    #
    # def enter_search_button(self):
    #     pass

    def Search(self):
        self.send_keys(self.search_bar,"IAS English")
        sleep(2)
        self.click(self.search_button)
        sleep(3)






