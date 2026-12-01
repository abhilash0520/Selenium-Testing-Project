from selenium import webdriver
from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory

class MockInterview(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators={
        'mv':(By.XPATH,'/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[5]/div[4]/a')
    }
    def click_mv(self):
        self.mv.click()