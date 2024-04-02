#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/13  11:04
# @Describe:
import allure
import pytest

from page.index_page import IndexPage
from test_case.base_testcase import BaseTestCase


class TestIndex(IndexPage, BaseTestCase):
    def setUp(self, **kwargs):
        super().setUp()
        self.open_page()

    @pytest.mark.index
    @allure.feature("首页")
    @allure.description("新手引导")
    def test_guild(self):
        from time import sleep
        sleep(20)
        return
        self.save_cookies('1.txt')
        with allure.step("现货 - 查看更多"):
            self._btn_guild_spot_click()
            self.go_back()
        with allure.step("合约 - 查看更多"):
            self._btn_guild_futures_click()
            self.go_back()
        with allure.step("超级钱包 - 查看更多"):
            self._btn_guild_super_wallet_click()
            self.go_back()
