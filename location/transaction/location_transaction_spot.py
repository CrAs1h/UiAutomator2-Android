#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  21:10
# @Describe:
from enum import Enum


class LocationTransactionSpot(Enum):
    # 切换交易对开关
    SWITCH_TRADING_PAIR = 'com.superex.ex:id/ivLeft'
    # 行情站搜索交易对按钮
    INPUT_SEARCH_PAIRS = 'com.superex.ex:id/etSearch'
    # 选择买入单
    TAB_BUY = 'com.superex.ex:id/cbBuySell'
    # 选择卖出单
    TAB_SELL = 'com.superex.ex:id/tvSell'
    # 挂单类型
    ORDER_METHOD_OPTION_OPEN = 'com.superex.ex:id/rlOrderMethod'
    # 限价单
    ORDER_METHOD_OPTION_LIMIT = ('com.superex.ex:id/tv', '限價單')
    # 市价单
    ORDER_METHOD_OPTION_MARKET_PRICE = ('com.superex.ex:id/tv', '市價單')
    # 成交额输入框
    INPUT_TURNOVER = 'com.superex.ex:id/etNum'
    # 买入按钮
    BTN_BUY = ('com.superex.ex:id/tvOperate', '買入')
    # 买入按钮
    BTN_SELL = ('com.superex.ex:id/tvOperate', '賣出')
