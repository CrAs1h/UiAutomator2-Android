#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  21:13
# @Describe:
import allure
from location.transaction.location_transaction_spot import LocationTransactionSpot
from common.object_map import ObjectMap

from config import config


class PageTransactionSpot(ObjectMap):

    @staticmethod
    def switch_trading_pair(d):
        return d(resourceId=LocationTransactionSpot.SWITCH_TRADING_PAIR.value)

    @staticmethod
    def input_search_pairs(d):
        # 行情的搜索框
        return d(resourceId=LocationTransactionSpot.INPUT_SEARCH_PAIRS.value)

    @staticmethod
    def tab_buy(d):
        return d(resourceId=LocationTransactionSpot.TAB_BUY.value)

    @staticmethod
    def tab_sell(d):
        return d(resourceId=LocationTransactionSpot.TAB_SELL.value)

    @staticmethod
    def order_method_option_open(d):
        return d(resourceId=LocationTransactionSpot.ORDER_METHOD_OPTION_OPEN.value)

    @staticmethod
    def order_method_option_limit(d):
        return d(resourceId=LocationTransactionSpot.ORDER_METHOD_OPTION_LIMIT.value[0],
                 text=LocationTransactionSpot.ORDER_METHOD_OPTION_LIMIT.value[1])

    @staticmethod
    def order_method_option_market_price(d):
        return d(resourceId=LocationTransactionSpot.ORDER_METHOD_OPTION_MARKET_PRICE.value[0],
                 text=LocationTransactionSpot.ORDER_METHOD_OPTION_MARKET_PRICE.value[1])

    @staticmethod
    def input_turnover(d):
        # 成交额
        return d(resourceId=LocationTransactionSpot.INPUT_TURNOVER.value)

    @staticmethod
    def btn_buy(d):
        # 买入按钮
        return d(resourceId=LocationTransactionSpot.BTN_BUY.value[0],
                 textContains=LocationTransactionSpot.BTN_BUY.value[1])

    @staticmethod
    def btn_sell(d):
        # 卖出按钮
        return d(resourceId=LocationTransactionSpot.BTN_SELL.value[0],
                 textContains=LocationTransactionSpot.BTN_SELL.value[1])


class PageTransactionSpotFunction(PageTransactionSpot):

    def change_pair(self, d, symbol: str):
        """
        :param d:
        :param symbol:
        :return:
        """
        with allure.step("点击打开交易对列表"):
            self.switch_trading_pair(d).click()
        with allure.step("清空搜索输入框"):
            PageTransactionSpot().input_search_pairs(d).clear_text()
        # 解析需要选择的交易区和交易对
        trading_area = symbol.split('_')[1]
        currency = symbol.split('_')[0]
        with allure.step("点击选择交易区"):
            d(text=trading_area.upper()).click()
        with allure.step("搜索交易对"):
            self.input_search_pairs(d).send_keys(currency)
        with allure.step("点击选择交易对"):
            d(text=symbol.upper().replace('_', '/')).click()
