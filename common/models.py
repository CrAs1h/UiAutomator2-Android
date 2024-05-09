#!/usr/bin/env python
# -*- coding: utf-8 -*-
import types
from enum import Enum, unique
from typing import Text, Dict, Callable, Union, Optional, List, Any
from dataclasses import dataclass
from pydantic import BaseModel


@dataclass
class TestMetrics:
    """ 用例执行数据 """
    passed: int
    failed: int
    broken: int
    skipped: int
    total: int
    pass_rate: float
    time: Text


class Config(BaseModel):
    project_name: Text
    env: Text
    tester_name: Text
    excel_report: bool
    devices: list
    package: Text
    main_activity: Text
    username: Text
    password: Text


if __name__ == '__main__':
    pass
