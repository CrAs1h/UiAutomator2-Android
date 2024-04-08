#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  21:10
# @Describe:
from enum import Enum


class LocationTransactionSpot(Enum):
    # 切换交易对开关
    switch_trading_pair = 'com.superex.ex:id/ivLeft'
    # 行情站搜索交易对按钮
    input_search_pairs = 'com.superex.ex:id/etSearch'
    # 行情币对框
    market_symbol = 'com.superex.ex:id/tvCoinName'
    # 选择买入单
    tab_buy = 'com.superex.ex:id/cbBuySell'
    # 选择卖出单
    tab_sell = 'com.superex.ex:id/tvSell'
    # 挂单类型
    order_method_option_open = 'com.superex.ex:id/rlOrderMethod'
    # 限价单
    order_method_option_limit = ('com.superex.ex:id/tv', '限價單')
    # 市价单
    order_method_option_market_price = ('com.superex.ex:id/tv', '市價單')
    # 成交额输入框
    input_turnover = 'com.superex.ex:id/etNum'
    # 买入按钮
    btn_buy = ('com.superex.ex:id/tvOperate', '買入')
    # 买入按钮
    btn_sell = ('com.superex.ex:id/tvOperate', '賣出')
