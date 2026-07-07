from time import sleep
from pages.base_page import BasePage

class E_gift(BasePage):

    e_gift_cart = ("xpath", "//div[text()='E Gift Card']")
    message = ("xpath","//textarea[@placeholder='Write your message here..']")
    name=("xpath","(//input[@type='text'])[2]")
    email=("xpath","//input[@type='email']")
    mobile=("xpath","//input[@type='number']")
    calander=("xpath","//input[@type='date']")
    add_to_cart=("xpath","//div[text()='ADD CARD']")

    def __init__(self,driver):
       super().__init__(driver)

    # def click_e_gift_cart(self):
    #     self.click(self.e_gift_cart)
    #
    # def scroll_down(self):
    #     self.driver.execute_script("window.scrollBy(0,300)")
    #
    # def enter_message(self):
    #     self.send_keys(self.message,"Happy Birthday")
    #
    #
    # def enter_name(self):
    #     self.send_keys(self.name,"Shwetha")
    #
    # def enter_email(self):
    #     self.send_keys(self.email,"Shwethatp6@gmail.com")
    #
    # def enter_mobile(self):
    #     self.send_keys(self.mobile,"9087678998")
    #
    # def click_add_to_cart(self):
    #     self.click(self.add_to_cart)


    def gift_e(self):
        self.click(self.e_gift_cart)
        sleep(2)
        self.driver.execute_script("window.scrollBy(0,300)")
        sleep(2)
        self.send_keys(self.message, "Happy Birthday")
        sleep(2)
        self.send_keys(self.name, "Shwetha")
        sleep(2)
        self.send_keys(self.email, "Shwethatp6@gmail.com")
        sleep(2)
        self.send_keys(self.mobile, "9087678998")
        sleep(2)
        self.send_keys(self.calander, "07/06/2026")
        self.click(self.add_to_cart)








