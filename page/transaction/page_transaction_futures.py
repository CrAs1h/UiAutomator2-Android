#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/7  15:15
# @Describe:
import allure
from location.transaction.location_transaction_futures import LocationTransactionFutures
from common.object_map import ObjectMap


class PageTransactionFutures(ObjectMap):

    @staticmethod
    def futures_trading_bootstrap_skip_button(d):
        # 合约交易引导跳过按钮
        return d(resourceId=LocationTransactionFutures.futures_trading_bootstrap_skip_button.value)

    @staticmethod
    def switch_trading_pair(d):
        return d(resourceId=LocationTransactionFutures.switch_trading_pair.value)

    @staticmethod
    def input_search_pairs(d):
        # 行情的搜索框
        return d(resourceId=LocationTransactionFutures.input_search_pairs.value)

    @staticmethod
    def left_trading_window(d):
        # 左侧浮动行情窗口
        return d(resourceId=LocationTransactionFutures.left_trading_window.value)

    @staticmethod
    def margin_mode(d):
        # 保证金模式 - 点击
        return d(resourceId=LocationTransactionFutures.margin_mode.value)

    @staticmethod
    def margin_mode_dialog(d):
        # 保证金模式 - 弹窗
        return d(resourceId=LocationTransactionFutures.margin_mode_dialog.value)

    @staticmethod
    def margin_mode_dialog_all(d):
        # 保证金模式 - 弹窗 - 全仓
        return d(resourceId=LocationTransactionFutures.margin_mode_dialog_all.value)

    @staticmethod
    def margin_mode_dialog_slow(d):
        # 保证金模式 - 弹窗 - 全仓
        return d(resourceId=LocationTransactionFutures.margin_mode_dialog_slow.value)

    @staticmethod
    def margin_mode_dialog_split(d):
        # 保证金模式 - 弹窗 - 全仓
        return d(resourceId=LocationTransactionFutures.margin_mode_dialog_split.value)

    @staticmethod
    def margin_mode_dialog_confirm(d):
        # 保证金模式 - 弹窗 - 全仓
        return d(resourceId=LocationTransactionFutures.margin_mode_dialog_confirm.value)

    @staticmethod
    def leverage_multiple(d):
        # 杠杆倍数
        return d(resourceId=LocationTransactionFutures.leverage_multiple.value)

    @staticmethod
    def futures_calculator(d):
        # 合约计算器
        return d(resourceId=LocationTransactionFutures.futures_calculator.value)

    @staticmethod
    def market_symbol(d, text=''):
        """
        行情的币对
        :param d
        :param text:交易对名称
        """
        return d(resourceId=LocationTransactionFutures.market_symbol.value, text=text)


class PageTransactionFuturesFunction(PageTransactionFutures):

    def change_pair(self, d, symbol: str):
        """
        :param d:
        :param symbol:
        :return:
        """
        # 如果已经打开就跳过
        if not self.left_trading_window(d).exists():
            with allure.step("点击打开交易对列表"):
                self.switch_trading_pair(d).click()
        with allure.step("清空搜索输入框"):
            if self.input_search_pairs(d).info['text'] != '搜索':
                self.input_search_pairs(d).clear_text()
        # 解析需要选择的交易区和交易对
        trading_area = symbol.split('_')[1]
        currency = symbol.split('_')[0]
        with allure.step("点击选择交易区"):
            d(text='全部').click()
        with allure.step("搜索交易对"):
            self.input_search_pairs(d).send_keys(currency)
        with allure.step("点击选择交易对"):
            self.market_symbol(d, symbol.upper().replace('_', '/')).click()
