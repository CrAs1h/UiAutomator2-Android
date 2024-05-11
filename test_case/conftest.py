from time import sleep
import pytest
from uiautomator2 import Device

from common.report_add_img import add_img_2_report
from common.driver import MyDriver
from page.page_index import PageIndex
from page.assets.page_assets import PageAssets
from page.assets.page_login import PageLoginFunction
from config import config


# 所有测试用例用一个driver
@pytest.fixture(scope='session')
def d() -> Device:
    global d
    d = MyDriver().get_driver()

    # TODO 关闭更新弹窗
    # if PageIndex(d).update_pop().exists():
    #     PageIndex(d).update_pop_later().click()

    # 关闭首页广告弹窗
    sleep(2)
    if PageIndex(d).index_ad_close().exists():
        PageIndex(d).index_ad_close().click()
    # TODO 检查登录状态：
    PageIndex(d).tab_bar_assets().click()
    if PageAssets(d).normal_login().exists():
        PageAssets(d).normal_login().click()
        # 登录
        PageLoginFunction(d).login()
        raise ValueError('请先登录账号！')
    return d


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    # 获取钩子方法的调用结果
    out = yield
    # 从钩子方法的调用结果中获取测试报告
    report = out.get_result()
    report.description = str(item.function.__doc__)

    if report.when == "call":
        if report.failed:
            # 失败了就截图
            # pass
            add_img_2_report(MyDriver().get_driver(), "失败截图", need_sleep=False)
        elif report.passed:
            pass
        else:
            pass
