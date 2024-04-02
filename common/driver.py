# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:04
# Author:   Otter.Lin
# Describe:
from selenium import webdriver
from seleniumbase import BaseCase

from config import config


class MyDriver(BaseCase):
    def get_new_driver(self, *args, **kwargs):
        """
        重写 BaseCase
        This method overrides get_new_driver() from BaseCase.
        :param args:
        :param kwargs:
        :return:
        """
        options = webdriver.ChromeOptions()
        options.add_argument("--disable-notifications")
        options.add_argument("--ignore-certificate-errors")
        # 允许忽略localhost上的TLS/SSL错误
        options.add_argument("--allow-insecure-localhost")
        # 无图形界面
        # options.add_argument("--headless")
        options.add_argument('--no-sandbox')  # 解决DevToolsActivePort文件不存在的报错
        options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                             "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36")

        options.add_experimental_option(
            "excludeSwitches", ["enable-automation", "enable-logging"],
        )
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        }
        options.add_experimental_option("prefs", prefs)
        driver = webdriver.Chrome(options=options)
        # 设置窗口大小，设置为1920*1080
        # driver.set_window_rect(0, 0, 1980, 1080)
        # 窗口最大化
        driver.maximize_window()
        # 设置TOKEN
        # driver.add_cookie(cookie_dict = {'name' : 'token', 'value' : config.token})
        return driver
