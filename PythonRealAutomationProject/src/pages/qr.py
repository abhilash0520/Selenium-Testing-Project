from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory

class QR(PageFactory):
    def __init__(self,driver):
        self.driver = driver

    locators={
        'sqr':(By.XPATH,'/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[6]/div[4]/a'),
        'toback':(By.XPATH,'/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div[3]/a')
    }

    def click_sqr(self):
        self.sqr.click()
    def click_toback(self):
        self.toback.click()