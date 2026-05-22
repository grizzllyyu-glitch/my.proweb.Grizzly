from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

class CoworkingPage:
    def __init__(self, driver):
        self.driver = driver
        self.btn_booking = (By.CSS_SELECTOR, "#app > div > div.coworking > div > button")
        self.choice_filial = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-container > div.material-dialog__window-body > div > div.container.coworking__page-dialog-follow-container > div.coworking__page-dialog-follow-branch > div:nth-child(1) > div.list-tile.coworking__page-dialog-follow-branch-item-list > div.list-tile__trailing")
        self.btn_select_filial = (By.CSS_SELECTOR, "#dialog > div.material-dialog.coworking__branch-dialog > div > div.material-dialog__window-actions > button:nth-child(2)")
        self.choice_day = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-container > div.material-dialog__window-body > div > div.container.coworking__page-dialog-follow-container > div.coworking__page-dialog-follow-date > div > div:nth-child(5) > button")
        self.choice_group = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-container > div.material-dialog__window-body > div > div.container.coworking__page-dialog-follow-container > div.list-tile.coworking__page-dialog-follow-list")
        self.accept_group = (By.CSS_SELECTOR, "#dialog > div:nth-child(2) > div > div.material-dialog__window-container > div.material-dialog__window-body > div > div > div > div.list-tile__trailing > button")
        self.btn_select_group = (By.CSS_SELECTOR, "#dialog > div:nth-child(2) > div > div.material-dialog__window-actions > button:nth-child(2)")
        self.set_time = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-container > div.material-dialog__window-body > div > div.container.coworking__page-dialog-follow-container > div.coworking__page-dialog-follow-timeseat > div:nth-child(1) > label")
        self.hours = (By.CSS_SELECTOR, "#dialog > div.material-dialog.timepicker > div > div.material-dialog__window-container > div.material-dialog__window-body > div > label:nth-child(1) > input")
        self.minutes = (By.CSS_SELECTOR, "#dialog > div.material-dialog.timepicker > div > div.material-dialog__window-container > div.material-dialog__window-body > div > label:nth-child(2) > input")
        self.btn_set_time = (By.CSS_SELECTOR, "#dialog > div.material-dialog.timepicker > div > div.material-dialog__window-actions > button:nth-child(2)")
        self.set_place = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-container > div.material-dialog__window-body > div > div.container.coworking__page-dialog-follow-container > div.coworking__page-dialog-follow-timeseat > div:nth-child(2) > div")
        self.radio_btn = (By.CSS_SELECTOR, "#dialog > div:nth-child(2) > div > div.material-dialog__window-container > div.material-dialog__window-body > div.coworking__page-dialog-time-seats > div:nth-child(1) > div.list-tile__trailing > button")
        self.btn_select_place = (By.CSS_SELECTOR, "#dialog > div:nth-child(2) > div > div.material-dialog__window-actions > button:nth-child(2)")
        self.btn_send = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-actions > button:nth-child(2)")
        self.btn_cancel = (By.CSS_SELECTOR, "#app > div > div.coworking > div > div.lazyscroll > div > div > div:nth-child(9) > div > div.flex.aic.jcsb.width100.gap5 > button")
        self.submit_cancel = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-actions > button:nth-child(2)")

    def click_btn_booking(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_booking)).click()

    def click_choice_filial(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.choice_filial)).click()

    def click_btn_select_filial(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_select_filial)).click()

    def click_choice_day(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.choice_day)).click()

    def click_choice_group(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.choice_group)).click()

    def click_accept_group(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.accept_group)).click()

    def click_btn_select_group(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_select_group)).click()

    def click_set_time(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.set_time)).click()

    def click_hours(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.hours)).click()

    def click_minutes(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.minutes)).click()

    # def enter_hours(self, hours):
    #     wait = WebDriverWait(self.driver, 10)
    #     wait.until(EC.presence_of_element_located(self.hours)).send_keys(hours)
    #
    # def enter_minutes(self, minutes):
    #     wait = WebDriverWait(self.driver, 10)
    #     wait.until(EC.presence_of_element_located(self.minutes)).send_keys(minutes)


    def click_btn_set_time(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_set_time)).click()

    def click_set_place(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.set_place)).click()

    def click_radio_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.radio_btn)).click()

    def click_btn_select_place(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_select_place)).click()

    def click_btn_send(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_send)).click()

    def click_btn_cancel(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_cancel)).click()

    def click_submit_cancel(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.submit_cancel)).click()