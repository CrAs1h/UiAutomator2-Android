#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/12  18:19
# @Describe:
from common.yaml_control import GetYamlData
from common.tools import ensure_path_sep
from common.models import Config

_data_config = GetYamlData(ensure_path_sep("\\config\\config.yaml")).get_yaml_data()
config = Config(**_data_config)
