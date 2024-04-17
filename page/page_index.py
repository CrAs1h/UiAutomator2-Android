#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/13  15:54
# @Describe:
from location.location_index import LocationIndex
from page.transaction.page_transaction_futures import PageTransactionFutures
from common.object_map import ObjectMap


class PageIndex(ObjectMap):
    @staticmethod
    def tab_bar_index(d):
        return d(text=LocationIndex.tab_bar_index.value)

    @staticmethod
    def tab_bar_market(d):
        return d(text=LocationIndex.tab_bar_market.value)

    @staticmethod
    def tab_bar_transaction(d):
        return d(resourceId=LocationIndex.tab_bar_transaction.value)

    @staticmethod
    def tab_bar_transaction_spot(d):
        return d(resourceId=LocationIndex.tab_bar_transaction_spot.value)

    @staticmethod
    def tab_bar_trading_dialog(d):
        return d(resourceId=LocationIndex.tab_bar_trading_dialog.value)

    @staticmethod
    def tab_bar_transaction_futures(d):
        return d(resourceId=LocationIndex.tab_bar_transaction_futures.value)

    @staticmethod
    def tab_bar_finance(d):
        return d(text=LocationIndex.tab_bar_finance.value)

    @staticmethod
    def tab_bar_assets(d):
        return d(text=LocationIndex.tab_bar_assets.value)

    @staticmethod
    def index_ad_content(d):
        return d(resourceId=LocationIndex.index_ad_content.value)

    @staticmethod
    def index_ad_close(d):
        return d(resourceId=LocationIndex.index_ad_close.value)


class PageIndexFunction(PageIndex):
    def open_spot_main_page(self, d):
        """
        打开现货主页
        :param d:
        :return:
        """
        if self.tab_bar_trading_dialog(d).exists():
            self.tab_bar_transaction_spot(d).click()
        else:
            self.tab_bar_transaction(d).click()
            if self.tab_bar_trading_dialog(d).exists():
                self.tab_bar_transaction_spot(d).click()
            else:
                self.tab_bar_transaction(d).click()

    def open_futures_main_page(self, d):
        """
        打开合约主页
        :param d:
        :return:
        """
        if self.tab_bar_trading_dialog(d).exists():
            self.tab_bar_transaction_futures(d).click()
        else:
            self.tab_bar_transaction(d).click()
            if self.tab_bar_trading_dialog(d).exists():
                self.tab_bar_transaction_futures(d).click()
            else:
                self.tab_bar_transaction(d).click()

        # 跳过合约交易引导功能
        if PageTransactionFutures().futures_trading_bootstrap_skip_button(d).exists():
            PageTransactionFutures().futures_trading_bootstrap_skip_button(d).click()


if __name__ == '__main__':
    from common.driver import MyDriver

    PageIndexFunction().open_spot_main_page(d=MyDriver().get_driver())
