# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:04
# Author:   Otter.Lin
# Describe:
from time import sleep

import uiautomator2 as u2
from uiautomator2 import Device

from common.log.log_decorator import INFO
from page.page_index import PageIndex
from page.assets.page_assets import PageAssets
from page.assets.page_login import PageLoginFunction
from config import config


class MyDriver:
    @staticmethod
    def connect():

        INFO.logger.info('1. 请确认被测设备ADB连接正常；')
        INFO.logger.info('2. 请确认被测设备AXT服务连接正常；')
        INFO.logger.info('3. 请确认已经安装APP，并且登录相应的【测试】账号；')
        INFO.logger.info('4. 请确认使用繁体语言（部分元素定位使用文本定位）。')

        try:
            # 连接设备
            driver = u2.connect(config.devices[0])

        except RuntimeError:
            INFO.logger.error('连接设备超时，請确认设备ADB连接正常，使用 adb devices 查看当前连接设备')
            return
        # driver.debug = True
        # 修改延迟为操作前延迟1S 操作后延迟1
        driver.settings['operation_delay'] = (0, 1)
        # 修改默认等待
        driver.settings['wait_timeout'] = 5
        return driver

    def get_driver(self):
        """
        驱动程序
        :return:
        """
        driver = self.connect()
        INFO.logger.info(f'设备信息: {driver.info}')
        INFO.logger.info(f'应用信息: {driver.app_current()}')
        # 获取设备当前信息
        # 如果当前是息屏状态需要启动屏幕
        if not driver.info['screenOn']:
            # 点亮屏幕
            driver.screen_on()
            # 等待屏幕点亮
            sleep(1)
            # 向上滑动 解锁
            if driver.info['currentPackageName'] != config.package:
                driver.swipe_ext('up')
        if driver.app_current()['package'] != config.package:
            # 启动APP
            driver.app_start(config.package, use_monkey=True)
            self.first_start(driver)

        if driver.app_current()['activity'] != config.main_activity:
            driver.app_stop(config.package)
            sleep(0.5)
            driver.app_start(config.package, use_monkey=True)
            sleep(2)
            self.first_start(driver)
        sleep(2)
        # 判断 APP 是否正常启动
        if driver.info['currentPackageName'] != config.package:
            raise RuntimeError(f"应用启动失败，包名：{config.package}")
        # 第一次启动等待 2 秒，可能有广告弹出
        sleep(2)
        return driver

    @staticmethod
    def first_start(d):
        # TODO 关闭更新弹窗
        # if PageIndex(d).update_pop().exists():
        #     PageIndex(d).update_pop_later().click()

        # 等待广告弹出
        sleep(2)
        # 关闭首页广告弹窗
        if PageIndex(d).index_ad_close().exists():
            PageIndex(d).index_ad_close().click()
        # 检查登录状态：
        PageIndex(d).tab_bar_assets().click()
        if PageAssets(d).normal_login().exists():
            PageAssets(d).normal_login().click()
            # 登录
            PageLoginFunction(d).login()
            raise ValueError('请先登录账号！')


if __name__ == '__main__':
    MyDriver().get_driver()
