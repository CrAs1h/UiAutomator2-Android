from time import sleep
import warnings

import allure
import pytest
from uiautomator2 import Device

from common.driver import MyDriver
from common.tools import get_project_path, sep, get_now_date_time_str


def add_report_img(d: Device, need_sleep=True):
    """
    截图并插入allure报告
    :param d:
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


def screenshot(title: str = '', body: str = ''):
    """
    自动截图传到步骤中
    """
    d = MyDriver().connect()
    name = 'SHOT_' + get_now_date_time_str() + ".PNG"
    path = get_project_path() + '\\' + sep(["report", "files", name])
    d.screenshot(path)
    # 插入描述
    if title == '':
        title = '无描述'
    allure.attach(body=body, name=title)
    # 插入图片
    allure.attach.file(source=path, name=name, attachment_type=allure.attachment_type.PNG)
    # warnings.warn("This is a warning, but ignoreme")
#
