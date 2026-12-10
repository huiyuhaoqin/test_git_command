#在类的内部执行的前置和后置

class Testcase():
    def setup_class(self):
        print("start")
    def teardown_class(self):
        print("end")
    def setUp(self):
        print("这是在类中的前置")
    def tearDown1(self):
        print("这是在类中的后置")








