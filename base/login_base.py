#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/12  17:57
# @Describe:
from enum import Enum


class LoginBase(Enum):
    # 用户名输入框
    INPUT_USERNAME = f"//*[@id='app']/div/div[2]/div[2]/div[1]/form/div[1]/div/div/input"
    # 密码输入框
    INPUT_PASSWORD = f"//*[@id='app']/div/div[2]/div[2]/div[1]/form/div[2]/div/div/input"
    # 登录按钮
    BTN_LOGIN = f"//*[@id='app']/div/div[2]/div[2]/div[1]/form/div[3]/div/button/span/em"
