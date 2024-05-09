#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/7  15:10
# @Describe:
from enum import Enum


class LocationTransactionFutures(Enum):
    # 合约交易引导 - 跳过按钮
    futures_trading_bootstrap_skip_button = 'com.superex.ex:id/tvJump'
    # 切换交易对开关
    switch_trading_pair = 'com.superex.ex:id/ivLeft'
    # 行情站搜索交易对按钮
    input_search_pairs = 'com.superex.ex:id/etSearch'
    # 行情币对框
    market_symbol = 'com.superex.ex:id/tvCoinName'
    # 左侧浮动行情窗口
    left_trading_window = 'com.superex.ex:id/fragmentLeft'
    # 保证金模式 - 点击
    margin_mode = 'com.superex.ex:id/ivModeChoose'
    # 保证金模式 - 弹窗
    margin_mode_dialog = ('android.widget.TextView', '保證金模式')
    # 保证金模式 - 弹窗 - 全仓
    margin_mode_dialog_all = 'com.superex.ex:id/tvMode1'
    # 保证金模式 - 弹窗 - 逐仓
    margin_mode_dialog_slow = 'com.superex.ex:id/tvMode2'
    # 保证金模式 - 弹窗 - 分仓
    margin_mode_dialog_split = 'com.superex.ex:id/tvMode3'
    # 保证金模式 - 弹窗 - 确认选择
    margin_mode_dialog_confirm = 'com.superex.ex:id/tvSure'
    # 打开杠杆倍数
    leverage_multiple = 'com.superex.ex:id/ivLeverageChoose'
    # 杠杆倍数 - 输入框
    leverage_multiple_input ="com.superex.ex:id/etLeverage"
    # 杠杆倍数 - 输入框
    leverage_multiple_confirm = "com.superex.ex:id/tvSure"
    # 开仓数量
    open_num = 'com.superex.ex:id/etNum'
    # 开多
    open_long = 'com.superex.ex:id/llOperate1'
    # 开空
    open_empty = 'com.superex.ex:id/llOperate2'
    # 合约计算器
    futures_calculator = 'com.superex.ex:id/ivComputer'

