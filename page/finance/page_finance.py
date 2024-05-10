import allure
from location.finance.location_finance import LocationFinance
from common.object_map import ObjectMap


class PageFinance(ObjectMap):

    def total_earnings(self):
        return self.d(resourceId=LocationFinance.total_earnings.value)

    def view_total_earnings(self):
        return self.d(resourceId=LocationFinance.view_total_earnings.value)

    def demand_deposit(self):
        return self.d(resourceId=LocationFinance.demand_deposit.value[0], index=LocationFinance.demand_deposit.value[1])

    def fixed_deposit(self):
        return self.d(resourceId=LocationFinance.fixed_deposit.value[0], index=LocationFinance.demand_deposit.value[1])

    def demand_deposit_num(self):
        return self.d(resourceId=LocationFinance.demand_deposit_num.value)

    def demand_deposit_quota_count(self):
        return self.d(resourceId=LocationFinance.demand_deposit_quota_count.value)

    def demand_deposit_agree(self):
        return self.d(resourceId=LocationFinance.demand_deposit_agree.value)

    def demand_deposit_buy_btn(self):
        return self.d(resourceId=LocationFinance.demand_deposit_buy_btn.value)

    def demand_deposit_result_confirm(self):
        return self.d(resourceId=LocationFinance.demand_deposit_result_confirm.value[0],
                      text=LocationFinance.demand_deposit_result_confirm.value[1])

    def deposit_positions_list(self, index: int = None):
        if index:
            return self.d(resourceId=LocationFinance.deposit_positions_list.value, index=index)
        else:
            return self.d(resourceId=LocationFinance.deposit_positions_list.value)

    def deposit_positions_detail_redemption(self):
        return self.d(resourceId=LocationFinance.deposit_positions_detail_redemption.value)

    def deposit_positions_detail_purchase(self):
        return self.d(resourceId=LocationFinance.deposit_positions_detail_purchase.value)

    def redemption_detail_text(self):
        return self.d(resourceId=LocationFinance.redemption_detail_text.value)

    def redemption_detail_all_btn(self):
        return self.d(resourceId=LocationFinance.redemption_detail_all_btn.value)

    def redemption_detail_agree(self):
        return self.d(resourceId=LocationFinance.redemption_detail_agree.value)

    def redemption_detail_confirm(self):
        return self.d(resourceId=LocationFinance.redemption_detail_confirm.value)

    def redemption_result_info_text(self):
        return self.d(resourceId=LocationFinance.redemption_result_info_text.value[0],
                      index=LocationFinance.redemption_result_info_text.value[1])

    def redemption_result_go_wallet(self):
        return self.d(resourceId=LocationFinance.redemption_result_go_wallet.value[0],
                      text=LocationFinance.redemption_result_go_wallet.value[1])


class PageFinanceFunction(PageFinance):
    pass


if __name__ == '__main__':
    from common.driver import MyDriver

    d = MyDriver().get_driver()

    a = PageFinance(d).redemption_result_info_text().get_text()
    print(a)
