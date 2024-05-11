import pytest

from common.tools import get_project_path, sep, get_now_date_time_str
from page.assets.page_assets import *
from page.page_index import PageIndexFunction
from pytest import skip
from common.report_utils import screenshot


class TestAssets:

    @classmethod
    def setup_class(cls):
        cls.symbol = 'eth_usdt'
        # 成交额
        cls.number = 10

    @pytest.mark.assets
    @pytest.mark.mock
    @pytest.mark.view
    @allure.feature("资产")
    @allure.description("查看各类资产")
    def test_view_assets(self, d):
        with allure.step("查看现货"):
            PageAssets(d).navigation_spot().click()
        with allure.step("查看P2P"):
            PageAssets(d).navigation_p2p().click()
            screenshot('看一眼什么？？？')
        with allure.step("查看合约"):
            PageAssets(d).navigation_swap().click()
        with allure.step("查看理财"):
            PageAssets(d).navigation_finance().click()
        with allure.step("查看总览"):
            PageAssets(d).navigation_overview().click()
            screenshot()
