from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory

class InterviewExam(PageFactory):
    def __init__(self,driver):
        self.driver = driver

    locators={
        'iviewexam':(By.ID,'ContentPlaceHolder1_a3')
    }

    def click_iviewexam(self):
        self.iviewexam.click()