#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  21:13
# @Describe:
import allure
from location.transaction.location_transaction_spot import LocationTransactionSpot
from common.object_map import ObjectMap
from uiautomator2 import Device


class PageTransactionSpot(ObjectMap):

    @staticmethod
    def switch_trading_pair(d):
        return d(resourceId=LocationTransactionSpot.switch_trading_pair.value)

    @staticmethod
    def input_search_pairs(d) -> Device:
        # 行情的搜索框
        return d(resourceId=LocationTransactionSpot.input_search_pairs.value)

    @staticmethod
    def market_symbol(d, text=''):
        """
        行情的币对
        :param d
        :param text:交易对名称
        """
        return d(resourceId=LocationTransactionSpot.market_symbol.value, text=text)

    @staticmethod
    def tab_buy(d):
        return d(resourceId=LocationTransactionSpot.tab_buy.value)

    @staticmethod
    def tab_sell(d):
        return d(resourceId=LocationTransactionSpot.tab_sell.value)

    @staticmethod
    def order_method_option_open(d):
        return d(resourceId=LocationTransactionSpot.order_method_option_open.value)

    @staticmethod
    def order_method_option_limit(d):
        return d(resourceId=LocationTransactionSpot.order_method_option_limit.value[0],
                 text=LocationTransactionSpot.order_method_option_limit.value[1])

    @staticmethod
    def order_method_option_market_price(d):
        return d(resourceId=LocationTransactionSpot.order_method_option_market_price.value[0],
                 text=LocationTransactionSpot.order_method_option_market_price.value[1])

    @staticmethod
    def input_turnover(d):
        # 成交额
        return d(resourceId=LocationTransactionSpot.input_turnover.value)

    @staticmethod
    def btn_buy(d):
        # 买入按钮
        return d(resourceId=LocationTransactionSpot.btn_buy.value[0],
                 textContains=LocationTransactionSpot.btn_buy.value[1])

    @staticmethod
    def btn_sell(d):
        # 卖出按钮
        return d(resourceId=LocationTransactionSpot.btn_sell.value[0],
                 textContains=LocationTransactionSpot.btn_sell.value[1])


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
            if PageTransactionSpot().input_search_pairs(d).info['text'] != '搜索':
                PageTransactionSpot().input_search_pairs(d).clear_text()
        # 解析需要选择的交易区和交易对
        trading_area = symbol.split('_')[1]
        currency = symbol.split('_')[0]
        with allure.step("点击选择交易区"):
            d(text=trading_area.upper()).click()
        with allure.step("搜索交易对"):
            self.input_search_pairs(d).send_keys(currency)
        with allure.step("点击选择交易对"):
            PageTransactionSpot().market_symbol(d, symbol.upper().replace('_', '/')).click()


if __name__ == '__main__':
    from common.driver import MyDriver

    d = MyDriver().get_driver()
    PageTransactionSpotFunction().change_pair(d, 'eth_usdt')
