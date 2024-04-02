#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/18  17:14
# @Describe:
from demjson import encode

from seleniumbase import BaseCase
from config import config
from common.tools import ensure_path_sep
from page.index_page import IndexPage


class BaseTestCase(BaseCase):
    def setUpClass(self):
        """
        测试类执行前调用的方法
        :return:
        """
        super().setUpClass()
        self.open(config.url)
        self.login_cookie()
        # 关闭广告弹窗
        IndexPage()._dialog_ad_close_click()

    def setUp(self, **kwargs):
        """
        测试用例执行前调用的方法
        :return:
        """
        super().setUp()

    def tearDown(self):
        """
        测试用例执行完毕
        :return:
        """
        self.save_teardown_screenshot()  # If test fails, or if "--screenshot"
        if self.has_exception():
            # <<< Run custom code if the test failed. >>>
            pass
        else:
            # <<< Run custom code if the test passed. >>>
            pass
        # (Wrap unreliable tearDown() code in a try/except block.)
        # <<< Run custom tearDown() code BEFORE the super().tearDown() >>>
        super().tearDown()

    def tearDownClass(self):
        """
        测试类执行完毕执行的方法
        :return:
        """
        super().tearDownClass()

    def login_cookie(self):
        """
        使用COOKIE登录
        :return:
        """
        filepath = ensure_path_sep('\\test_case\\saved_cookies\\cookie.txt')

        with open(filepath, 'w+') as f:
            temp = [{
                "domain": ".superex.bike",
                "expiry": 1811358248,
                "httpOnly": False,
                "name": "token",
                "path": "/",
                "sameSite": "Lax",
                "secure": False,
                "value": config.token
            }]
            f.write(encode(temp))

        # 写入登录信息到COOKIE
        self.load_cookies(name=filepath)
        self.open(config.url)
