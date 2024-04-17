#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/4/2  21:13
# @Describe:
import allure
from location.assets.location_assets import LocationAssets
from common.object_map import ObjectMap


class PageAssets(ObjectMap):

    def normal_login(self):
        return self.d(resourceId=LocationAssets.normal_login.value)


class PageAssetsFunction:
    pass

if __name__ == '__main__':
    from common.driver import MyDriver
    d = MyDriver().get_driver()
    PageAssets(d).normal_login()