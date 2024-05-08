#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  21:10
# @Describe:
from enum import Enum


class LocationLogin(Enum):
    # 账号（邮箱/手机号）
    username = 'com.superex.ex:id/etLoginCurrent'
    # 密码
    password = 'com.superex.ex:id/etPwd'
    # 登录按钮
    login_btn = 'com.superex.ex:id/tvNext'
