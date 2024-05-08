#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  20:46
# @Describe:
from time import sleep

import allure
import pytest

from page.transaction.page_transaction_spot import PageTransactionSpot, PageTransactionSpotFunction
from page.page_index import PageIndexFunction


class TestTransactionSpot:
    def setup_class(cls):
        cls.symbol = 'eth_usdt'
        # 成交额
        cls.number = 10

    def test_spot2(self, d):
        PageTransactionSpot(d).btn_buy().click()
        message = d.toast.get_message()
        print(message)

    @pytest.mark.index
    @allure.feature("现货")
    @allure.description("现货交易")
    def test_spot(self, d):
        with allure.step("打开现货交易页面"):
            PageIndexFunction(d).open_spot_main_page()
        with allure.step("切换交易对"):
            PageTransactionSpotFunction(d).change_pair(self.symbol)
        with allure.step("点击买入按钮"):
            PageTransactionSpot(d).tab_buy().click()
        with allure.step("选择挂单类型"):
            PageTransactionSpot(d).order_method_option_open().click()
        with allure.step('选择市价单'):
            PageTransactionSpot(d).order_method_option_market_price().click()
        with allure.step('输入成交额'):
            PageTransactionSpot(d).input_turnover().clear_text()
            PageTransactionSpot(d).input_turnover().send_keys(self.number)
        with allure.step('买入按钮'):
            # todo 去登录的情况没有写
            PageTransactionSpot(d).btn_buy().click()
        with allure.step('获取Toast内容'):
            toast_text = d.toast.get_message(wait_timeout=5)
            print(toast_text)
