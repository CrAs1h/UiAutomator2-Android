# _*_ coding: utf-8 _*_
# Time:     2024/5/9 16:03
# Author:   Otter.Lin
# Describe:
import cv2
from cnocr import CnOcr

from common.tools import get_project_path, sep, get_now_date_time_str
from common.log.log_decorator import INFO

"""
已废弃，可以直接使用U2 的官方方法去实现断言
"""
def assert_toast(d, assert_data):
    # 文件名
    name = 'SHOT_' + get_now_date_time_str() + ".png"
    path = get_project_path() + '\\' + sep(["files", "screenshot", name])
    out_path = path.replace('.png', '_OUT.png')
    # 保存截图
    d.screenshot(path)
    # 读取图片尽心裁剪
    img = cv2.imread(path)
    # 获取当前屏幕分辨率
    width = d.info['displayWidth']
    height = d.info['displayHeight']
    # 裁剪合适的大小
    if width == 1080 and height == 1920:
        # 裁剪坐标为[y0:y1, x0:x1]
        cropped = img[1721:1775, 182:924]
        # 保存裁剪的图片
        cv2.imwrite(out_path, cropped)
    else:
        raise ValueError('屏幕分辨率不兼容')
    # 繁体OCR 识别
    # out = 1
    out = CnOcr(rec_model_name='chinese_cht_PP-OCRv3').ocr(out_path)
    toast_text = out[0]['text']
    INFO.logger.info(f"预期值：{assert_data} . 实际值：{toast_text}")
    assert len(assert_data) == len(toast_text)
    true_num = 0
    for i in range(0, len(assert_data)):
        if assert_data[i] == toast_text[i]:
            true_num += 1
    INFO.logger.info(f"准确率：{true_num / len(assert_data)}")
    # 准确率要大于 0.75
    assert true_num / len(assert_data) > 0.75
