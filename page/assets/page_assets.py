#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  21:13
# @Describe:
import allure
from location.assets.location_assets import LocationAssets
from common.object_map import ObjectMap


class PageAssets(ObjectMap):

    def normal_login(self):
        return self.d(resourceId=LocationAssets.normal_login.value)

    # 导航 - 总览
    def navigation_overview(self):
        return self.d(resourceId=LocationAssets.top_navigation.value).child().child(
            index=LocationAssets.navigation_overview.value)

    # 导航 - 现货
    def navigation_spot(self):
        return self.d(resourceId=LocationAssets.top_navigation.value).child().child(
            index=LocationAssets.navigation_spot.value)

    # 导航 - P2P
    def navigation_p2p(self):
        return self.d(resourceId=LocationAssets.top_navigation.value).child().child(
            index=LocationAssets.navigation_p2p.value)

    # 导航 - 合约
    def navigation_swap(self):
        return self.d(resourceId=LocationAssets.top_navigation.value).child().child(
            index=LocationAssets.navigation_swap.value)

    # 导航 - 金融
    def navigation_finance(self):
        return self.d(resourceId=LocationAssets.top_navigation.value).child().child(
            index=LocationAssets.navigation_finance.value)

    # 总览 - 隐藏资产
    def overview_hide_assets_btn(self):
        return self.d(resourceId=LocationAssets.overview_hide_assets_btn.value)

    # 总览 - BTC 估值
    def overview_assets_btc_price(self):
        return self.d(resourceId=LocationAssets.overview_assets_btc_price.value)

    # 总览 - 法币估值
    def overview_legal_price(self):
        return self.d(resourceId=LocationAssets.overview_legal_price.value)

    # 总览 - 法币切换按钮
    def overview_legal_change_btn(self):
        return self.d(resourceId=LocationAssets.overview_legal_change_btn.value)

    # 总览 - 新手大礼包按钮
    def overview_novax_btn(self):
        return self.d(resourceId=LocationAssets.overview_novax_btn.value)

    # 总览 - 充币
    def overview_deposit_btn(self):
        return self.d(resourceId=LocationAssets.overview_deposit_btn.value)

    # 总览 - 提现
    def overview_withdraw_btn(self):
        return self.d(resourceId=LocationAssets.overview_withdraw_btn.value)

    # 总览 - 划转
    def overview_transfer_btn(self):
        return self.d(resourceId=LocationAssets.overview_transfer_btn.value)

    # 总览 - 资产组合 - 现货
    def overview_group_spot_btn(self):
        return self.d(resourceId=LocationAssets.overview_group_spot_btn.value)

    # 总览 - 资产组合 - P2P
    def overview_group_p2p_btn(self):
        return self.d(resourceId=LocationAssets.overview_group_p2p_btn.value)

    # 总览 - 资产组合 - 合约
    def overview_group_swap_btn(self):
        return self.d(resourceId=LocationAssets.overview_group_swap_btn.value)

    # 总览 - 资产组合 - 金融
    def overview_group_finance_btn(self):
        return self.d(resourceId=LocationAssets.overview_group_finance_btn.value)


class PageAssetsFunction:
    pass


if __name__ == '__main__':
    from common.driver import MyDriver

    d = MyDriver().connect()
    PageAssets(d).navigation_spot().click()
    PageAssets(d).navigation_overview().click()

