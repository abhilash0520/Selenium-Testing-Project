from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory

class SoftwareInstall(PageFactory):
    def __init__(self,driver):
        self.driver = driver
    locators={
        'si':(By.XPATH,'/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[5]/div[2]/a')
    }

    def click_si(self):
        self.si.click()