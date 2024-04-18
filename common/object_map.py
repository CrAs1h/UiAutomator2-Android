import datetime
import os.path
import time

from common.tools import get_project_path, sep
from config import Config
from uiautomator2 import Device


class ObjectMap:

    def __init__(self, d:Device):
        self.d = d
        print(self.d)