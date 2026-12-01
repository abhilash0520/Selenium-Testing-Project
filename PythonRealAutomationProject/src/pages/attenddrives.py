from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class AttendDrives(PageFactory):
    def __init__(self,driver):
        self.driver = driver
    locators={
        'attend':(By.ID,'ContentPlaceHolder1_ahrefattenddrive'),
        'goback':(By.XPATH,'/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[4]/a')

    }
    def click_attend(self):
        self.attend.click()
    def click_goback(self):
        self.goback.click()