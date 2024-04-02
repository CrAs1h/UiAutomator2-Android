#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/13  15:54
# @Describe:
from selenium.webdriver.common.by import By

from base.index_base import IndexBase
from common.object_map import ObjectMap
from config import config

class IndexPage(ObjectMap):
    def open_page(self, language: str = 'zh-TC'):
        """
        :param language: zh-TC
        :return:
        """
        self.open(config.url + '/index/' + language)

    def _dialog_ad_view_click(self):
        """
        弹窗广告跳转
        :return:
        """
        return self.element_click(By.XPATH, IndexBase.DIALOG_AD_VIEW)

    def _dialog_ad_close_click(self):
        """
        弹窗广告关闭按钮
        :return:
        """
        return self.element_click(By.XPATH, IndexBase.DIALOG_AD_CLOSE_BTN)

    def _btn_guild_spot_click(self):
        """
        新手引导 - 现货 - 查看更多按钮点击
        :return:
        """
        return self.element_click(By.XPATH, IndexBase.BTN_GUIDE_SPOT)

    def _btn_guild_futures_click(self):
        """
        新手引导 - 合约 - 查看更多按钮点击
        :return:
        """
        return self.element_click(By.XPATH, IndexBase.BTN_GUIDE_FUTURES)

    def _btn_guild_super_wallet_click(self):
        """
        新手引导 - 超级钱包 - 查看更多按钮点击
        :return:
        """
        return self.element_click(By.XPATH, IndexBase.BTN_GUIDE_SUPER_WALLET)


class IndexFunction(IndexPage):
    pass

