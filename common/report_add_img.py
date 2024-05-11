#! /usr/bin/python3
# coding=utf-8
# @Time: 2022/7/24 4:27 PM
# @Author: william

from time import sleep

import allure
from uiautomator2 import Device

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


def add_img_path_2_report(img_path, step_name):
    """
    将图片插入Allure报告
    :param img_path:图片路径
    :param step_name:步骤名称
    :return:
    """
    allure.attach.file(img_path, step_name, allure.attachment_type.PNG)
