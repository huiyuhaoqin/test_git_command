import pytest
class TestCase():
    def test_case01(db):
        num = 1 + 1
        assert num == 2, "断言失败，1+1不等于2"
        print("断言成功，1+1=2")
    def test_case02(self,init_function):
        num = 1 + 2
        print("dayin:{}".format(init_function))
        assert num == 3, "断言失败，1+2不等于3"