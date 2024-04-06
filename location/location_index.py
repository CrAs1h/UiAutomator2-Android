#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/13  15:48
# @Describe:
from enum import Enum


class LocationIndex(Enum):
    # 底部导航 - 首页
    TAB_BAR_INDEX = '首頁'
    # 底部导航 - 行情
    TAB_BAR_MARKET = '行情'
    # 底部导航 - 交易
    TAB_BAR_TRANSACTION = '交易'
    # 底部导航 - 交易 - 现货
    TAB_BAR_TRANSACTION_SPOT = 'com.superex.ex:id/tvSpot'
    # 底部导航 - 交易 - 合约
    TAB_BAR_TRANSACTION_FUTURES = 'com.superex.ex:id/tvContract'
    # 底部导航 - 金融
    TAB_BAR_FINANCE = '金融'
    # 底部导航 - 资产
    TAB_BAR_ASSETS = '資産'

    # 广告弹窗 - 内容
    INDEX_AD_CONTENT = 'com.superex.ex:id/ivImg'
    # 广告弹窗 - 关闭按钮
    INDEX_AD_CLOSE = 'com.superex.ex:id/ivClose'

