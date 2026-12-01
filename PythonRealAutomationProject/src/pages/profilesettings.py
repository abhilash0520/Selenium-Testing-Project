from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class ProfileSettingsPage(PageFactory):
    def __init__(self,driver):
        self.driver = driver

    locators={
        'ps':(By.XPATH,'/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[4]/div[3]/a'),
        'up':(By.ID,'ContentPlaceHolder1_hlEditContact'),
        'cd':(By.ID,'ContentPlaceHolder1_RadioButtonList1_0'),
        'save':(By.ID,'ContentPlaceHolder1_btnSubmit'),
        'cancel':(By.ID,'ContentPlaceHolder1_btncancel'),
        'resupdate':(By.ID,'ContentPlaceHolder1_hlUploadResume'),
        'browseres':(By.ID,'ContentPlaceHolder1_btnBrowse'),
        'update':(By.ID,'ContentPlaceHolder1_btnUpload'),
        'home':(By.XPATH,'/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div[2]/div[2]/a'),
    }
    def click_ps(self):
        self.ps.click()
    def click_up(self):
        self.up.click()
    def click_cd(self):
        self.cd.click()
    def click_save(self):
        self.save.click()
    def click_cancel(self):
        self.cancel.click()
    def click_resupdate(self):
        self.resupdate.click()
    def click_browseres(self):
        self.browseres.click()
    def click_update(self):
        self.update.click()
    def click_home(self):
        self.home.click()