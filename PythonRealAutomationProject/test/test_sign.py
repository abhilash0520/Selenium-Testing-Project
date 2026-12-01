from selenium import webdriver
import time

from src.pages.skillgunmain import SkillgunMainPage
from src.pages.placementdrive import PlacementDrive
from src.pages.profilesettings import ProfileSettingsPage
from src.pages.appliedrive import AppliedDrive
from src.pages.attenddrives import AttendDrives
from src.pages.mockinterview import MockInterview
from src.pages.qr import QR
from src.pages.interviewexam import InterviewExam
from src.pages.softwareinstall import SoftwareInstall

driver = webdriver.Chrome()
def test_skillgunmain():
    driver.get("https://skillgun.com/")
    s=SkillgunMainPage(driver)
    s.enter_mobile('7995448821')
    time.sleep(2)
    s.enter_email('adepuabhilash88@gmail.com')
    time.sleep(1)
    s.enter_passwd('Abhilash@2004')
    time.sleep(1)
    s.click_cb()
    time.sleep(8)
    s.click_lg()
    time.sleep(5)
    assert 'Home' in driver.current_url
def test_newplace():
    n=PlacementDrive(driver)
    n.click_npd()
    time.sleep(5)
    assert 'NewPlacementDrive' in driver.current_url
    driver.back()
    time.sleep(2)
    assert 'Home' in driver.current_url
def test_appliedrive():
    n=AppliedDrive(driver)
    n.click_applied()
    time.sleep(2)
    assert 'AppliedDrives' in driver.current_url
    n.click_gback()
    time.sleep(2)
    assert 'Home' in driver.current_url
def test_profilesettings():
    n=ProfileSettingsPage(driver)
    n.click_ps()
    time.sleep(2)
    assert 'ProfileSetting' in driver.current_url
    n.click_up()
    time.sleep(2)
    n.click_cd()
    time.sleep(2)
    n.click_save()
    time.sleep(2)
    assert 'EditContactDetails' in driver.current_url
    n.click_cancel()
    time.sleep(2)
    assert 'ProfileSetting' in driver.current_url
    n.click_resupdate()
    time.sleep(3)
    n.click_browseres()
    time.sleep(12)
    n.click_update()
    time.sleep(4)
    assert 'UploadResume' in driver.current_url
    n.click_home()
    time.sleep(2)
    assert 'Home' in driver.current_url
def test_attenddrive():
    n=AttendDrives(driver)
    n.click_attend()
    time.sleep(4)
    assert 'AttendedDriveDetails' in driver.current_url
    n.click_goback()
    assert 'Home' in driver.current_url
def test_mock():
    n=MockInterview(driver)
    n.click_mv()
    time.sleep(5)
    assert 'MockInterviewTips' in driver.current_url
    driver.back()
    time.sleep(2)
    assert 'Home' in driver.current_url
def test_iviewexam():
    n=InterviewExam(driver)
    n.click_iviewexam()
    time.sleep(5)
    assert 'ScheduledDriveTests' in driver.current_url
    driver.back()
    time.sleep(2)
    assert 'Home' in driver.current_url
def test_si():
    n=SoftwareInstall(driver)
    n.click_si()
    time.sleep(4)
    assert 'SoftwareInstallationHelp' in driver.current_url
    driver.back()
    time.sleep(2)
    assert 'Home' in driver.current_url
def test_qr():
    n=QR(driver)
    n.click_sqr()
    time.sleep(4)
    assert 'Student_QR_Code' in driver.current_url
    n.click_toback()
    time.sleep(2)
    assert 'Home' in driver.current_url