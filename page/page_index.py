#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/13  15:54
# @Describe:
from time import sleep

from location.location_index import LocationIndex
from page.transaction.page_transaction_futures import PageTransactionFutures
from common.object_map import ObjectMap


class PageIndex(ObjectMap):
    def tab_bar_index(self):
        return self.d(text=LocationIndex.tab_bar_index.value)

    def tab_bar_market(self):
        return self.d(text=LocationIndex.tab_bar_market.value)

    def tab_bar_transaction(self):
        return self.d(resourceId=LocationIndex.tab_bar_transaction.value)

    def tab_bar_transaction_spot(self):
        return self.d(resourceId=LocationIndex.tab_bar_transaction_spot.value)

    def tab_bar_trading_dialog(self):
        return self.d(resourceId=LocationIndex.tab_bar_trading_dialog.value)

    def tab_bar_transaction_futures(self):
        return self.d(resourceId=LocationIndex.tab_bar_transaction_futures.value)

    def tab_bar_finance(self):
        return self.d(text=LocationIndex.tab_bar_finance.value)

    def tab_bar_assets(self):
        return self.d(resourceId=LocationIndex.tab_bar_assets.value[0], text=LocationIndex.tab_bar_assets.value[1])

    def index_ad_content(self):
        return self.d(resourceId=LocationIndex.index_ad_content.value)

    def index_ad_close(self):
        return self.d(resourceId=LocationIndex.index_ad_close.value)

    def update_pop(self):
        # todo 更新定位的弹窗有问题
        return self.d(resourceId=LocationIndex.update_pop.value)

    def update_pop_later(self):
        return self.d(resourceId=LocationIndex.update_pop_later.value)


class PageIndexFunction(PageIndex):
    def open_spot_main_page(self):
        """
        打开现货主页
        :return:
        """
        if self.tab_bar_trading_dialog().exists():
            self.tab_bar_transaction_spot().click()
        else:
            self.tab_bar_transaction().click()
            if self.tab_bar_trading_dialog().exists():
                self.tab_bar_transaction_spot().click()
            else:
                self.tab_bar_transaction().click()
                self.tab_bar_transaction_spot().click()

    def open_futures_main_page(self):
        """
        打开合约主页
        :return:
        """
        if self.tab_bar_trading_dialog().exists():
            self.tab_bar_transaction_futures().click()
        else:
            # 打开弹窗
            self.tab_bar_transaction().click()
            if self.tab_bar_trading_dialog().exists():
                self.tab_bar_transaction_futures().click()
            else:
                self.tab_bar_transaction().click()
                self.tab_bar_transaction_futures().click()

        # 跳过合约交易引导功能
        if PageTransactionFutures(self.d).futures_trading_bootstrap_skip_button().exists():
            PageTransactionFutures(self.d).futures_trading_bootstrap_skip_button().click()


if __name__ == '__main__':
    from common.driver import MyDriver

    PageIndexFunction(d=MyDriver().get_driver()).open_futures_main_page()
