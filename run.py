import os

import traceback
import pytest

from common.log.log_control import INFO
from common.allure.error_case_excel import ErrorCaseExcel
from page.page_index import PageIndex
from page.assets.page_assets import PageAssets
from page.assets.page_login import PageLoginFunction
from config import config
from common.driver import MyDriver


def run():
    # 从配置文件中获取项目名称
    try:
        INFO.logger.info('START')

        # 基础信息检查
        # 检查登录状态：
        d = MyDriver().get_driver()
        PageIndex(d).tab_bar_assets().click()
        if PageAssets(d).normal_login().exists():
            PageAssets(d).normal_login().click()
            # 登录
            PageLoginFunction(d).login()
            raise ValueError('请先登录账号！')

        # 判断现有的测试用例，如果未生成测试代码，则自动生成
        # TestCaseAutomaticGeneration().get_case_automatic()

        pytest.main([
            '-s',
            '-W',
            'ignore:Module already imported:pytest.PytestWarning',
            '--alluredir',
            './report/tmp',
            '--instafail',
            "--clean-alluredir"
        ])
        #
        # pytest.main(['-s', '-W', 'ignore:Module already imported:pytest.PytestWarning'])

        """
        --reruns: 失败重跑次数
        --count: 重复执行次数
        -v: 显示错误位置以及错误的详细信息
        -s: 等价于 pytest --capture=no 可以捕获print函数的输出
        -q: 简化输出信息
        -m: 运行指定标签的测试用例
        -x: 一旦错误，则停止运行
        --maxfail: 设置最大失败次数，当超出这个阈值时，则不会在执行测试用例
        --reruns=3", "--reruns-delay=2
        """

        os.system(r"allure generate ./report/tmp -o ./report/html --clean")

        if config.excel_report:
            ErrorCaseExcel().write_case()

        # 程序运行之后，自动启动报告，如果不想启动报告，可注释这段代码
        # os.system(f"allure serve ./report/tmp -h 0.0.0.0 -p 9991")
        os.system(f"allure serve ./report/tmp -h 127.0.0.1 -p 9991")

    except Exception:
        # 如有异常，相关异常发送邮件
        e = traceback.format_exc()
        # send_email = SendEmail(AllureFileClean.get_case_count())
        # send_email.error_mail(e)
        raise e


if __name__ == '__main__':
    run()
