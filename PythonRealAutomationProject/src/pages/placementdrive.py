from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory


class PlacementDrive(PageFactory):

    def __init__(self, driver):
        self.driver = driver

    locators = {
        'npd': (By.ID, 'ContentPlaceHolder1_ahrefnewdrive'),
    }

    def click_npd(self):
        self.npd.click()