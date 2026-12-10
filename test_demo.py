#在类的内部执行的前置和后置

class Testcase():
    def setup_class(self):
        print("start")
    def teardown_class(self):
        print("end")
    def setUp(self):
        print("这是在类中的前置")
    def tearDown(self):
        print("这是在类中的后置")

    def test_case01(self):
        num =1+1
        assert num==2,"断言失败，1+1不等于2"
        print("断言通过")

    def test_case02(self):
        num =1+2
        assert num==3,"断言失败，1+2不等于3"
        print("断言通过")





