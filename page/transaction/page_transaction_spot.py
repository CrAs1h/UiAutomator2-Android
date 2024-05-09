#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  21:13
# @Describe:
import allure
from location.transaction.location_transaction_spot import LocationTransactionSpot
from common.object_map import ObjectMap


class PageTransactionSpot(ObjectMap):

    def switch_trading_pair(self):
        return self.d(resourceId=LocationTransactionSpot.switch_trading_pair.value)

    def input_search_pairs(self):
        # 行情的搜索框
        return self.d(resourceId=LocationTransactionSpot.input_search_pairs.value)

    def market_symbol(self, text=''):
        """
        行情的币对
        :param text:交易对名称
        """
        return self.d(resourceId=LocationTransactionSpot.market_symbol.value, text=text)

    def tab_buy(self):
        return self.d(resourceId=LocationTransactionSpot.tab_buy.value)

    def tab_sell(self):
        return self.d(resourceId=LocationTransactionSpot.tab_sell.value)

    def order_method_option_open(self):
        return self.d(resourceId=LocationTransactionSpot.order_method_option_open.value)

    def order_method_option_limit(self):
        return self.d(resourceId=LocationTransactionSpot.order_method_option_limit.value[0],
                      text=LocationTransactionSpot.order_method_option_limit.value[1])

    def order_method_option_market_price(self):
        return self.d(resourceId=LocationTransactionSpot.order_method_option_market_price.value[0],
                      text=LocationTransactionSpot.order_method_option_market_price.value[1])

    def input_turnover(self):
        # 成交额
        return self.d(resourceId=LocationTransactionSpot.input_turnover.value)

    def btn_buy(self):
        # 买入按钮
        return self.d(resourceId=LocationTransactionSpot.btn_buy.value[0],
                      textContains=LocationTransactionSpot.btn_buy.value[1])

    def btn_sell(self):
        # 卖出按钮
        return self.d(resourceId=LocationTransactionSpot.btn_sell.value[0],
                      textContains=LocationTransactionSpot.btn_sell.value[1])


class PageTransactionSpotFunction(PageTransactionSpot):

    def change_pair(self, symbol: str):
        """
        :param symbol:
        :return:
        """
        with allure.step("点击打开交易对列表"):
            self.switch_trading_pair().click()
        with allure.step("清空搜索输入框"):
            if self.input_search_pairs().info['text'] != '搜索':
                self.input_search_pairs().clear_text()
        # 解析需要选择的交易区和交易对
        trading_area = symbol.split('_')[1]
        currency = symbol.split('_')[0]
        with allure.step("点击选择交易区"):
            self.d(text=trading_area.upper()).click()
        with allure.step("搜索交易对"):
            self.input_search_pairs().send_keys(currency)
        with allure.step("点击选择交易对"):
            self.market_symbol(symbol.upper().replace('_', '/')).click()


if __name__ == '__main__':
    from common.driver import MyDriver

    d = MyDriver().get_driver()
    PageTransactionSpotFunction(d).change_pair('eth_usdt')

    message = d.toast.get_message()
    print(message)