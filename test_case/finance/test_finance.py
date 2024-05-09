from time import sleep

import allure
import pytest

from page.page_index import PageIndex
from page.finance.page_finance import PageFinance, PageFinanceFunction


class TestFinance:
    def setup_class(cls):
        # 成交额
        cls.number = 10

    @pytest.mark.fincance
    @allure.feature("理财")
    @allure.description("购买活期理财")
    def test_finance_buy(self, d):
        with allure.step("打开理财页面"):
            PageIndex(d).tab_bar_finance().click()
        with allure.step("查看累计收益"):
            PageFinance(d).view_total_earnings().click()
        with allure.step("返回理财页面"):
            PageIndex(d).tab_bar_finance().click()
        with allure.step("打开活期理财详情页面"):
            PageFinance(d).demand_deposit().click()
        sleep(2)
        with allure.step("获取当前剩余申购额度"):
            demand_deposit_quota_count = str(PageFinance(d).demand_deposit_quota_count().get_text())
        assert int(demand_deposit_quota_count.replace(' USDT', '')) >= self.number, '当前可申购额度不足'
        with allure.step("输入购买数量"):
            PageFinance(d).demand_deposit_num().set_text(self.number)
        with allure.step("同意条款"):
            PageFinance(d).demand_deposit_agree().click()
        with allure.step("输入购买数量"):
            PageFinance(d).demand_deposit_buy_btn().click()
        with allure.step("购买成功后点击完成"):
            PageFinance(d).demand_deposit_result_confirm().click()

        with allure.step("查看累计收益"):
            PageFinance(d).view_total_earnings().click()
        with allure.step("断言持仓数量大于等于 1 "):
            assert PageFinance(d).deposit_positions_list().count >= 1
        with allure.step("查看第一个活期理财持仓详情页面"):
            PageFinance(d).deposit_positions_list(index=0).click()
