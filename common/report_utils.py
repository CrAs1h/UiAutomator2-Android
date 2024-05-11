#! /usr/bin/python3
# coding=utf-8
# @Time: 2022/7/24 4:27 PM
# @Author: william

from time import sleep

import allure
from uiautomator2 import Device

from common.driver import MyDriver
from common.tools import get_project_path, sep, get_now_date_time_str


def add_img_2_report(d: Device, step_name, need_sleep=True):
    """
    截图并插入allure报告
    :param d:
    :param step_name:
    :param need_sleep:
    :return:
    """
    name = 'SHOT_' + get_now_date_time_str() + ".PNG"
    path = get_project_path() + '\\' + sep(["report", "files", name])
    if need_sleep:
        sleep(2)
    d.screenshot(path)
    allure.attach.file(
        source=path,
        name=name,
        attachment_type=allure.attachment_type.PNG
    )


def screenshot(info: str = None):
    """
    自动截图传到步骤中
    """
    d = MyDriver().connect()
    name = 'SHOT_' + get_now_date_time_str() + ".PNG"
    path = get_project_path() + '\\' + sep(["report", "files", name])
    d.screenshot(path)
    # 插入描述
    allure.attach(body=info, name=info)
    # 插入图片
    allure.attach.file(source=path, name=name, attachment_type=allure.attachment_type.PNG)
    raise Warning('请人工核对测试步骤是否正确')
