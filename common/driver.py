# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:04
# Author:   Otter.Lin
# Describe:
from time import sleep

import uiautomator2 as u2

from common.log.log_decorator import INFO
from config import config


class MyDriver:
    @staticmethod
    def get_driver():
        """
        驱动程序
        :return:
        """
        INFO.logger.info('1. 请确认被测设备ADB连接正常；')
        INFO.logger.info('2. 请确认被测设备AXT服务连接正常；')
        INFO.logger.info('3. 请确认已经安装APP，并且登录相应的【测试】账号；')
        INFO.logger.info('4. 请确认使用繁体语言（部分元素定位使用文本定位）。')
        # 连接设备
        driver = u2.connect(config.devices[0])
        # driver.debug = True
        # 修改延迟为操作前延迟1S 操作后延迟1
        driver.settings['operation_delay'] = (0, 0)
        # 修改默认等待
        driver.settings['wait_timeout'] = 5
        # 获取设备当前信息
        driver_info = driver.info
        # 如果当前是息屏状态需要启动屏幕
        if not driver_info['screenOn']:
            # 点亮屏幕
            driver.screen_on()
            # 向上滑动 解锁
            driver.swipe_ext('up')

        # 解锁 上滑解锁
        # 启动APP
        driver.app_start(config.package, use_monkey=True)
        # 第一次启动等待 2 秒，可能有广告弹出
        sleep(2)
        return driver


if __name__ == '__main__':
    MyDriver().get_driver()
