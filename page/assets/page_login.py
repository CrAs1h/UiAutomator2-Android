from location.assets.location_login import LocationLogin
from common.object_map import ObjectMap
from config import config


class PageLogin(ObjectMap):

    def username(self):
        return self.d(resourceId=LocationLogin.username.value)

    def password(self):
        return self.d(resourceId=LocationLogin.password.value)

    def login_btn(self):
        return self.d(resourceId=LocationLogin.login_btn.value)


class PageLoginFunction(PageLogin):
    def login(self, username: str = None, password: str = None):
        # 默认正好密码
        if username is None or password is None:
            username = config.username
            password = config.password
        self.username().set_text(username)
        self.password().set_text(password)
        self.login_btn().click()


if __name__ == '__main__':
    from common.driver import MyDriver

    d = MyDriver().get_driver()
    PageLoginFunction(d).login()
