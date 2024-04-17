# Ui Automator2 Android

---
## 框架介绍

```text
基于Pytest + allure + uiautomator2
```
## 运行环境

- Python < 3.10.x  `过高可能要更新依赖导致代码不兼容`
- Jdk 1.7 - 1.9
- Allure 2.9.45

## 项目安装教程

### 系统环境安装

- [Windows搭建Python教程] (http://c.biancheng.net/view/4161.html)
- [JDK的最详细的安装教程] (https://www.cnblogs.com/zll-wyf/p/15095664.html)
- [allure的安装及配置] (https://blog.csdn.net/m0_49225959/article/details/117194318)

### 项目依赖安装

1. Linux系统安装虚拟环境  `pip install virtualenv`
2. Windows安装虚拟环境  `pip install virtualenvwrapper-win`
3. 创建虚拟环境  `mkvirtualenv uiautomator2-android`
4. Pycharm配置应用虚拟环境  `c:\user\[User]\Envs\selenium_web\Script\python.exe`
5. 重启Pycharm 或 在Pycharm Terminal 中  `workon test_engine`  进入虚拟环境
6. 服务器使用 `source` 进入虚拟环境
7. 安装项目依赖包  `pip install -r requirements.txt`

## 执行方法
- 执行所有测试用例 ` python run.py`
- 演示模式，高亮选择器`pytest my_first_test.py --demo`
- 启动报告服务，需要项目中已经生成报告文件 **/report** `allure serve ./report/tmp -h 127.0.0.1 -p 9991`
- 


## 基础写法
- [SeleniumBase（API 参考）](https://seleniumbase.io/help_docs/chinese/)


## 基本目录结构

```text
├── base                                    // 页面元素定位表达式
├── common                                  // 项目主方法类
├── config                                  // 配置文件类
│   └── config.yaml                         // 项目公告配置文件
│   └── urls.yaml                           // 网站URL路径集合
├── data                                    // 代理录制的测试用例存放目录
├── files                                   // 上传文件接口所需的文件存放区域
├── logs                                    // 日志
├── page                                    // 基于BASE类的页面常用方法
├── report                                  // 测试报告
├── test_case                               // 测试用例代码
├── .gitignore                              // 忽略的文件  
├── README.md                               // 说明文件
├── requirements.txt                        // 项目依赖
├── pytest.ini                              // PYTEST配置文件
└── run.py                                  // 运行入口  
```
## 模拟器常用
```shell
# 链接MUMU模拟器
adb connect 127.0.0.1:7555
# 启动UI调试工具
appinspector
```
## 参考文献及项目
* [seleniumbase](https://seleniumbase.io/)
* [u2](https://blog.csdn.net/qq_43540385/article/details/127243814)
