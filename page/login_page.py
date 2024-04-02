#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/12  18:15
# @Describe:
from selenium.webdriver.common.by import By

from base.login_base import LoginBase
from common.object_map import ObjectMap
from common.logging.log_control import INFO
from config import Config


class LoginPage(ObjectMap):
    def open_page(self):
        self.open(Config.url + self.LOGIN)

    def input_username_value(self, input_value):
        """
        账号框输入按钮输入
        :param input_value:
        :return:
        """
        INFO.logger.info(f"输入:{input_value}")
        xpath = LoginBase.INPUT_USERNAME
        return self.element_fill_value(By.XPATH, xpath, input_value)

    def input_password_value(self, input_value):
        """
        输入密码
        :param input_value:
        :return:
        """
        INFO.logger.info(f"输入:{input_value}")
        xpath = LoginBase.INPUT_PASSWORD
        return self.element_fill_value(By.XPATH, xpath, input_value)

    def click_login_btn(self):
        """
        点击登录按钮
        :return:
        """
        xpath = LoginBase.BTN_LOGIN
        return self.element_click(By.XPATH, xpath)


#
#
# class LoginFunction(LoginPage):
#
#     def login_by_username(self, username, password):
#         self.input_password_value(username)
#         self.input_username_value(password)
#         self.click_login_btn()


if __name__ == '__main__':
    pass
