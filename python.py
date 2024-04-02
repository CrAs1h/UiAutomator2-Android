#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/18  17:26
# @Describe:
from config import config

with open('cookie.json', 'w+') as f:
    temp = [{
        "domain": ".superex.bike",
        "expiry": 1811358248,
        "httpOnly": False,
        "name": "token",
        "path": "/",
        "sameSite": "Lax",
        "secure": False,
        "value": config.token
    }]
    f.write(str(temp))

