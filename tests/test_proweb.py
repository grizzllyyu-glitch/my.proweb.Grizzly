import time
from time import sleep

from pages.Auth_page import AuthPage
from pages.home_page import HomePage
from pages.lessons_page import LessonsPage
from pages.coworking_page import CoworkingPage


#Chrome
def test_auth_chrome(driver_chrome):
    driver_chrome.get('https://my.proweb.uz/log-in?q=/home')
    auth_page = AuthPage(driver_chrome)
    auth_page.click_btn_uz()
    time.sleep(2)
    auth_page.enter_login('998901788898')
    time.sleep(2)
    auth_page.click_btn_login()
    time.sleep(2)
    auth_page.enter_password('Aziz1727')
    time.sleep(2)
    auth_page.click_btn_submit()
    time.sleep(3)
    try:
        auth_page.click_dropdown_session()
        time.sleep(2)
        auth_page.click_btn_finish()
        time.sleep(5)
    except:
        pass

    home_page = HomePage(driver_chrome)
    home_page.click_video_instruction()
    time.sleep(2)
    home_page.click_btn_fullscreen()
    time.sleep(10)
    home_page.click_press_video()
    time.sleep(2)
    home_page.click_btn_pause()
    time.sleep(2)
    home_page.click_fullscreen_exit()
    time.sleep(2)
    home_page.click_logo()
    time.sleep(5)
    home_page.click_group_card()
    time.sleep(5)

    lessons_page = LessonsPage(driver_chrome)
    lessons_page.click_btn_lessons()
    time.sleep(2)
    lessons_page.click_lesson_card()
    time.sleep(2)
    lessons_page.click_btn_play_video()
    time.sleep(2)
    lessons_page.click_btn_fullscreen()
    time.sleep(10)
    lessons_page.click_press_video()
    time.sleep(2)
    lessons_page.click_btn_pause()
    time.sleep(2)
    lessons_page.click_fullscreen_exit()
    time.sleep(2)
    lessons_page.click_btn_back()
    time.sleep(2)


    home_page.click_btn_coworking()
    time.sleep(2)

    coworking_page = CoworkingPage(driver_chrome)
    coworking_page.click_btn_booking()
    time.sleep(2)
    coworking_page.click_choice_filial()
    time.sleep(2)
    coworking_page.click_btn_select_filial()
    time.sleep(2)
    coworking_page.click_choice_day()
    time.sleep(2)
    coworking_page.click_choice_group()
    time.sleep(2)
    coworking_page.click_accept_group()
    time.sleep(2)
    coworking_page.click_btn_select_group()
    time.sleep(2)
    coworking_page.click_set_time()
    time.sleep(2)
    # coworking_page.enter_hours(12)
    coworking_page.click_hours()
    time.sleep(2)
    # coworking_page.enter_minutes(00)
    coworking_page.click_minutes()
    time.sleep(2)
    coworking_page.click_btn_set_time()
    time.sleep(2)
    coworking_page.click_set_place()
    time.sleep(2)
    coworking_page.click_radio_btn()
    time.sleep(2)
    coworking_page.click_btn_select_place()
    time.sleep(2)
    coworking_page.click_btn_send()
    time.sleep(2)
    coworking_page.click_btn_cancel()
    time.sleep(2)
    coworking_page.click_submit_cancel()
    time.sleep(2)





    home_page.click_profile_icon()
    time.sleep(2)
    home_page.click_btn_exit()
    time.sleep(2)
    home_page.click_btn_confirm_exit()

def test_invalid_auth_chrome(driver_chrome):
    driver_chrome.get('https://my.proweb.uz/log-in?q=/home')
    auth_page = AuthPage(driver_chrome)
    auth_page.click_btn_uz()
    time.sleep(2)
    auth_page.enter_login('998901788898')
    time.sleep(2)
    auth_page.click_btn_login()
    time.sleep(2)
    auth_page.enter_password('Aziz1729')
    time.sleep(2)
    auth_page.click_btn_submit()
    try:
        auth_page.click_dropdown_session()
        time.sleep(2)
        auth_page.click_btn_finish()
    except:
        pass

