import allure
import pytest

from page.transaction.page_transaction_futures import PageTransactionFutures, PageTransactionFuturesFunction
from page.page_index import PageIndexFunction
from common.assert_utils import assert_toast


class TestTransactionFutures:

    def setup_class(cls):
        cls.symbol = 'eth_usdt'
        # 成交额
        cls.number = 10

    @pytest.mark.futures
    @allure.feature("合约")
    @allure.description("合约交易")
    def test_futures(self, d):
        with allure.step("打开合约交易页面，并跳过引导"):
            PageIndexFunction(d).open_futures_main_page()
        with allure.step("切换交易对"):
            PageTransactionFuturesFunction(d).change_pair(self.symbol)
        with allure.step("切换保证金模式"):
            PageTransactionFuturesFunction(d).change_margin_mode()
        with allure.step("切换杠杆倍数"):
            PageTransactionFuturesFunction(d).change_leverage_multiple()
        with allure.step("输入成交额"):
            PageTransactionFutures(d).open_num().set_text(self.number)
        with allure.step("开多"):
            PageTransactionFutures(d).open_long().click()
        assert_toast(d, '委拖失敗')
