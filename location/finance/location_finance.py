from enum import Enum


class LocationFinance(Enum):
    # 累计收益数量
    total_earnings = 'com.superex.ex:id/tvTotalAccount'
    # 查看累计收益
    view_total_earnings = "com.superex.ex:id/ivTotal"
    # 活期存款
    demand_deposit = ("com.superex.ex:id/clRegular", 0)
    # 定期存款
    fixed_deposit = ("com.superex.ex:id/clRegular", 1)

    # 活期购买页面 - 数量
    demand_deposit_num = 'com.superex.ex:id/etCount'
    # 活期购买页面 - 剩余额度
    demand_deposit_quota_count = 'com.superex.ex:id/tvQuotaCount'
    # 活期购买页面 - 同意条款
    demand_deposit_agree = 'com.superex.ex:id/ivPrivate'
    # 活期购买页面 - 购买按钮
    demand_deposit_buy_btn = 'com.superex.ex:id/tvPurchase'
    # 活期购买页面 - 购买结果 - 完成
    demand_deposit_result_confirm = ('com.superex.ex:id/tvPurchase', '完成')

    # 持仓明细 - 列表
    deposit_positions_list = 'com.superex.ex:id/clRoot'

    # 持仓详情 - 赎回
    deposit_positions_detail_redemption = 'com.superex.ex:id/tvRedemption'
    # 持仓详情 - 继续申购
    deposit_positions_detail_purchase = 'com.superex.ex:id/tvPurchaseBottom'

    # 赎回详情 - 数量
    redemption_detail_text = 'com.superex.ex:id/etCount'
    # 赎回详情 - 全部赎回按钮
    redemption_detail_all_btn = 'com.superex.ex:id/tvAllMention'
    # 赎回详情 - 同意协议
    redemption_detail_agree = 'com.superex.ex:id/ivPrivate'
    # 赎回详情 - 确认赎回
    redemption_detail_confirm = 'com.superex.ex:id/tvPurchase'

    # 赎回结果页面 - 信息
    redemption_result_info_text = ('com.superex.ex:id/tvState', 2)
    # 赎回结果页面 - 去钱包页面
    redemption_result_go_wallet = ('com.superex.ex:id/tvRedemption', '去錢包頁面')
