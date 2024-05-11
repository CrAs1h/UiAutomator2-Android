from time import sleep
import pytest
from uiautomator2 import Device

from common.report_utils import add_img_2_report
from common.driver import MyDriver


# 所有测试用例用一个driver
@pytest.fixture(scope='session')
def d() -> Device:
    global d
    d = MyDriver().get_driver()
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
            add_img_2_report(MyDriver().get_driver(), "失败截图", need_sleep=False)
        elif report.passed:
            print(item.function)
        elif report.skipped:
            pass
        else:
            pass
