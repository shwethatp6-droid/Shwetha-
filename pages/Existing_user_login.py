import pytest
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
class Login(BasePage):
    account=("xpath","//div[@class='sc-AxhCb kBVzqu']")
    existing_user=("xpath","//a[text()='Existing User']")
    Email=("xpath","//input[@type='email']")
    password=("xpath","//input[@type='password']")
    continue_=("xpath","//div[text()='CONTINUE']")

    def click_account(self):
       self.click(self.account)

    def click_existing_user(self):
        self.click(self.existing_user)

    def enter_email(self):
        self.send_keys(self.Email,"shwethatp6@gmail.com")

    def enter_password(self):
        self.send_keys(self.password,"shwethatp@6")

    def click_continue_(self):
        self.click(self.continue_)




