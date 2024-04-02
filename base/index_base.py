#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/13  15:48
# @Describe:
from enum import Enum


class IndexBase(Enum):
    # 首页广告弹窗
    DIALOG_AD_VIEW = "//*[@id='app']/div[2]/div/div/img"
    # 首页广告弹窗关闭按钮
    DIALOG_AD_CLOSE_BTN = "//*[@id='app']/div[2]/div/p/i"

    # 新手引导

    # 如何进行现货交易 - 了解更多按钮
    BTN_GUIDE_SPOT = """//*[@id="app"]/div/div[2]/div[6]/div[2]/div/div[2]/div[4]/div[1]/div[4]/a"""
    # 如何进行合约交易 - 了解更多按钮
    BTN_GUIDE_FUTURES = """//*[@id="app"]/div/div[2]/div[6]/div[2]/div/div[2]/div[4]/div[1]/div[4]/a"""
    # 如何进行超级钱包交易 - 了解更多按钮
    BTN_GUIDE_SUPER_WALLET = """//*[@id="app"]/div/div[2]/div[6]/div[2]/div/div[2]/div[4]/div[3]/div[4]/a"""