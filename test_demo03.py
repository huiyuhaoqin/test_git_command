import pytest


class TestLogin():
    @pytest.mark.smoke
    def test_login_success(self):
        '''测试用例登录成功'''
        print("用例1登录成功")

    def test_login_faled(self):
        '''登录失败'''
        print("---用例2，登录失败")
class TestLogout():
    @pytest.mark.smoke
    def test_logout_success(self):
        '''测试用例3退出成功'''
    def test_logout_faled(self):
        '''退出失败'''
        print("---用例4：退出失败")