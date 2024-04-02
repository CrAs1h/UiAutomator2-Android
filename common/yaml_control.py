#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
import ast

import yaml.scanner


class GetYamlData:
    """ 获取 yaml 文件中的数据 """

    def __init__(self, yaml_path):
        self.yaml_path = str(yaml_path)

    def get_yaml_data(self) -> dict:
        """
        获取 yaml 中的数据
        :param: yaml_path:
        :return: 返回字典类型格式的数据对象
        """
        # 判断文件是否存在
        if os.path.exists(self.yaml_path):
            data = open(self.yaml_path, 'r', encoding='utf-8')
            try:
                _res = yaml.load(data, Loader=yaml.FullLoader)

            except UnicodeDecodeError:
                # 防止解码错误加入另外一种编码方式
                data = open(self.yaml_path, 'r', encoding='gb2312')
                _res = yaml.load(data, Loader=yaml.FullLoader)
        else:
            raise FileNotFoundError("文件路径不存在")
        return _res

    def write_yaml_data(self, key: str, value) -> int:
        """
        更改 yaml 文件中的值, 并且保留注释内容
        :param key: 字典的key
        :param value: 写入的值
        :return:
        """
        with open(self.yaml_path, 'r', encoding='utf-8') as file:
            # 创建了一个空列表，里面没有元素
            lines = []
            for line in file.readlines():
                if line != '\n':
                    lines.append(line)
            file.close()

        with open(self.yaml_path, 'w', encoding='utf-8') as file:
            flag = 0
            for line in lines:
                left_str = line.split(":")[0]
                if key == left_str and '#' not in line:
                    newline = f"{left_str}: {value}"
                    line = newline
                    file.write(f'{line}\n')
                    flag = 1
                else:
                    file.write(f'{line}')
            file.close()
            return flag



if __name__ == '__main__':
    # from demjson import encode
    res = GetYamlData(r"C:\Users\Administrator\PycharmProjects_me\test_engine\test_data\activity_v3_public_ieos.yaml"
                      ).get_yaml_data()
