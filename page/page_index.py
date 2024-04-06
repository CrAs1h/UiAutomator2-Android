#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/13  15:54
# @Describe:
from location.location_index import LocationIndex
from common.object_map import ObjectMap

from config import config


class PageIndex(ObjectMap):
    @staticmethod
    def tab_bar_index(d):
        return d(text=LocationIndex.TAB_BAR_INDEX.value)

    @staticmethod
    def tab_bar_market(d):
        return d(text=LocationIndex.TAB_BAR_MARKET.value)

    @staticmethod
    def tab_bar_transaction(d):
        return d(text=LocationIndex.TAB_BAR_TRANSACTION.value)

    @staticmethod
    def tab_bar_transaction_spot(d):
        return d(resourceId=LocationIndex.TAB_BAR_TRANSACTION_SPOT.value)

    @staticmethod
    def tab_bar_transaction_futures(d):
        return d(resourceId=LocationIndex.TAB_BAR_TRANSACTION_FUTURES.value)

    @staticmethod
    def tab_bar_finance(d):
        return d(text=LocationIndex.TAB_BAR_FINANCE.value)

    @staticmethod
    def tab_bar_assets(d):
        return d(text=LocationIndex.TAB_BAR_ASSETS.value)

    @staticmethod
    def index_ad_content(d):
        return d(resourceId=LocationIndex.INDEX_AD_CONTENT.value)

    @staticmethod
    def index_ad_close(d):
        return d(resourceId=LocationIndex.INDEX_AD_CLOSE.value)


class PageIndexFunction(PageIndex):
    def open_spot_main_page(self, d):
        """
        打开现货主页
        :param d:
        :return:
        """
        self.tab_bar_transaction(d).click()
        self.tab_bar_transaction(d).click()
        self.tab_bar_transaction_spot(d).click()

    def open_futures_main_page(self, d):
        """
        打开合约主页
        :param d:
        :return:
        """
        self.tab_bar_transaction(d).click()
        self.tab_bar_transaction(d).click()
        self.tab_bar_transaction_futures(d).click()
