from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class AppliedDrive(PageFactory):
    def __init__(self,driver):
        self.driver = driver
    locators={
        'applied':(By.ID,'ContentPlaceHolder1_ahrefapplieddrive'),
        'gback':(By.XPATH,'/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div[1]/fieldset/div[2]/a')
    }
    def click_applied(self):
        self.applied.click()
    def click_gback(self):
        self.gback.click()