#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  21:10
# @Describe:
from enum import Enum


class LocationAssets(Enum):
    # 顶部导航
    top_navigation = 'com.superex.ex:id/mainTables'
    navigation_overview = 0
    navigation_spot = 1
    navigation_p2p = 2
    navigation_swap = 3
    navigation_finance = 4

    # 普通登录按钮
    normal_login = 'com.superex.ex:id/tvLogin'

    # 总览 - 隐藏资产
    overview_hide_assets_btn = 'com.superex.ex:id/ivSee'
    # 总览 - BTC 估值
    overview_assets_btc_price = 'com.superex.ex:id/tvPrice'
    # 总览 - 法币估值
    overview_legal_price = 'com.superex.ex:id/tvEquivalent'
    # 总览 - 法币切换按钮
    overview_legal_change_btn = 'com.superex.ex:id/llRate'
    # 总览 - 新手大礼包按钮
    overview_novax_btn = 'com.superex.ex:id/tvNoAssert'

    # 总览 - 充币
    overview_deposit_btn = 'com.superex.ex:id/tvCb'
    # 总览 - 提现
    overview_withdraw_btn = 'com.superex.ex:id/tvTb'
    # 总览 - 划转
    overview_transfer_btn = 'com.superex.ex:id/tvHz'

    # 总览 - 资产组合 - 现货
    overview_group_spot_btn = 'com.superex.ex:id/llSpot'
    # 总览 - 资产组合 - P2P
    overview_group_p2p_btn = 'com.superex.ex:id/llP2p'
    # 总览 - 资产组合 - 合约
    overview_group_swap_btn = 'com.superex.ex:id/llUSwap'
    # 总览 - 资产组合 - 金融
    overview_group_finance_btn = 'com.superex.ex:id/llFinance'
