#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/13  11:04
# @Describe:
from time import sleep

import allure
import pytest

from page.login_page import LoginPage


class TestLogin(LoginPage):
    @pytest.mark.login
    @allure.feature("登录")
    @allure.description("登录")
    def test_login(self):
        """使用错误的账号登录"""
        with allure.step("登录"):
            self.input_username_value(1111)
            # self.login_by_username('test_engine_0001@gmail.com','Aa123456')
            sleep(3)

