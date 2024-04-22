import allure
import pytest

from page.transaction.page_transaction_futures import PageTransactionFutures, PageTransactionFuturesFunction
from page.page_index import PageIndexFunction


class TestTransactionFutures:

    def setup_class(cls):
        cls.symbol = 'eth_usdt'
        # 成交额
        cls.number = 10

    @pytest.mark.index
    @allure.feature("合约")
    @allure.description("合约交易")
    def test_futures(self, d):
        with allure.step("打开合约交易页面，并跳过引导"):
            PageIndexFunction(d).open_futures_main_page(d)
        with allure.step("切换交易对"):
            PageTransactionFuturesFunction(d).change_pair(d, self.symbol)
