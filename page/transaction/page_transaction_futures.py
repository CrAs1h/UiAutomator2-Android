#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/7  15:15
# @Describe:
import random

import allure
from location.transaction.location_transaction_futures import LocationTransactionFutures
from common.object_map import ObjectMap
from uiautomator2.exceptions import UiObjectNotFoundError


class PageTransactionFutures(ObjectMap):

    def futures_trading_bootstrap_skip_button(self):
        # 合约交易引导跳过按钮
        return self.d(resourceId=LocationTransactionFutures.futures_trading_bootstrap_skip_button.value)

    def switch_trading_pair(self):
        return self.d(resourceId=LocationTransactionFutures.switch_trading_pair.value)

    def input_search_pairs(self):
        # 行情的搜索框
        return self.d(resourceId=LocationTransactionFutures.input_search_pairs.value)

    def left_trading_window(self):
        # 左侧浮动行情窗口
        return self.d(resourceId=LocationTransactionFutures.left_trading_window.value)

    def margin_mode(self):
        # 保证金模式 - 点击
        return self.d(resourceId=LocationTransactionFutures.margin_mode.value)

    def margin_mode_dialog(self):
        # 保证金模式 - 弹窗
        return self.d(resourceId=LocationTransactionFutures.margin_mode_dialog.value)

    def margin_mode_dialog_all(self):
        # 保证金模式 - 弹窗 - 全仓
        return self.d(resourceId=LocationTransactionFutures.margin_mode_dialog_all.value)

    def margin_mode_dialog_slow(self):
        # 保证金模式 - 弹窗 - 全仓
        return self.d(resourceId=LocationTransactionFutures.margin_mode_dialog_slow.value)

    def margin_mode_dialog_split(self):
        # 保证金模式 - 弹窗 - 全仓
        return self.d(resourceId=LocationTransactionFutures.margin_mode_dialog_split.value)

    def margin_mode_dialog_confirm(self):
        # 保证金模式 - 弹窗 - 全仓
        return self.d(resourceId=LocationTransactionFutures.margin_mode_dialog_confirm.value)

    def leverage_multiple(self):
        # 杠杆倍数
        return self.d(resourceId=LocationTransactionFutures.leverage_multiple.value)

    def leverage_multiple_input(self):
        return self.d(resourceId=LocationTransactionFutures.leverage_multiple_input.value)

    def leverage_multiple_confirm(self):
        return self.d(resourceId=LocationTransactionFutures.leverage_multiple_confirm.value)

    def open_num(self):
        return self.d(resourceId=LocationTransactionFutures.open_num.value)

    def open_long(self):
        return self.d(resourceId=LocationTransactionFutures.open_long.value)

    def open_empty(self):
        return self.d(resourceId=LocationTransactionFutures.open_empty.value)

    def futures_calculator(self):
        # 合约计算器
        return self.d(resourceId=LocationTransactionFutures.futures_calculator.value)

    def market_symbol(self, text=''):
        """
        行情的币对
        :param text:交易对名称
        """
        return self.d(resourceId=LocationTransactionFutures.market_symbol.value, text=text)


class PageTransactionFuturesFunction(PageTransactionFutures):

    def change_pair(self, symbol: str):
        """
        :param symbol:
        :return:
        """
        # 如果已经打开就跳过
        if not self.left_trading_window().exists():
            with allure.step("点击打开交易对列表"):
                self.switch_trading_pair().click()

        with allure.step("清空搜索输入框"):
            if self.input_search_pairs().info['text'] != '搜索':
                self.input_search_pairs().clear_text()
        # 解析需要选择的交易区和交易对
        trading_area = symbol.split('_')[1]
        currency = symbol.split('_')[0]
        with allure.step("点击选择交易区"):
            self.d(text='全部').click()
        with allure.step("搜索交易对"):
            self.input_search_pairs().send_keys(currency)
        with allure.step("点击选择交易对"):
            self.market_symbol(symbol.upper().replace('_', '/')).click()

    def change_margin_mode(self, mode: int = 0):
        """
        切换保证金模式
        :param mode: 1全部，2逐，3分仓
        :return:
        """
        with allure.step("打开保证金模式弹窗"):
            self.margin_mode().click()
        with allure.step("切换模式"):
            if mode == 0:
                mode = random.randint(1, 3)
            if mode == 1:
                self.margin_mode_dialog_all().click()
            elif mode == 2:
                self.margin_mode_dialog_slow().click()
            elif mode == 3:
                self.margin_mode_dialog_split().click()
            else:
                raise ValueError('保证金类型错误，mode: 1全部，2逐，3分仓')
        with allure.step("确认切换"):
            self.margin_mode_dialog_confirm().click()

    def change_leverage_multiple(self, value: int = 100):
        with allure.step("打开杠杆倍数"):
            self.leverage_multiple().click()
        with allure.step("切换倍数"):
            self.leverage_multiple_input().set_text(value)
        with allure.step("确认倍数"):
            self.leverage_multiple_confirm().click()


if __name__ == '__main__':
    from common.driver import MyDriver
    #
    # PageTransactionFuturesFunction(MyDriver().get_driver()).change_margin_mode()


    d = MyDriver().get_driver()
    message = d.toast.get_message(wait_timeout=1)
    print(message)
    PageTransactionFutures(d).open_long().click()
    message = d.toast.get_message(wait_timeout=1)
    print(message)