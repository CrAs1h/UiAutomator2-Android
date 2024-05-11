import pytest

from page.assets.page_assets import *
from page.page_index import PageIndexFunction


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
        with allure.step("查看合约"):
            PageAssets(d).navigation_swap().click()
        with allure.step("查看理财"):
            PageAssets(d).navigation_finance().click()
        with allure.step("查看总览"):
            PageAssets(d).navigation_overview().click()
        with allure.step("ERRORSDSDSDADS"):
            assert 1==2