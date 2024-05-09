#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/13  15:48
# @Describe:
from enum import Enum


class LocationIndex(Enum):
    # 底部导航 - 首页
    tab_bar_index = 'com.superex.ex:id/navigation_home'
    # 底部导航 - 行情
    tab_bar_market = 'com.superex.ex:id/navigation_price'
    # 底部导航 - 交易
    tab_bar_transaction = 'com.superex.ex:id/navigation_trade'
    # 底部导航 - 交易 - 现货
    tab_bar_transaction_spot = 'com.superex.ex:id/tvSpot'
    # 底部导航 - 交易 - 合约
    tab_bar_transaction_futures = 'com.superex.ex:id/tvContract'
    # 底部导航 - 选择合约现货的弹窗
    tab_bar_trading_dialog = 'com.superex.ex:id/clTradeDialog'
    # 底部导航 - 金融
    tab_bar_finance = 'com.superex.ex:id/navigation_contract'
    # 底部导航 - 资产
    tab_bar_assets = 'com.superex.ex:id/navigation_wallet'

    # 广告弹窗 - 内容
    index_ad_content = 'com.superex.ex:id/ivImg'
    # 广告弹窗 - 关闭按钮
    index_ad_close = 'com.superex.ex:id/ivClose'

    # 更新弹窗 - 内容
    update_pop = 'android:id/content'
    # 更新弹窗 - 暂不更新
    update_pop_later = 'com.superex.ex:id/tvNotNeed'
