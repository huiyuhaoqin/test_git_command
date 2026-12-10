import pytest

@pytest.mark.run(order=2)
def test_01():
    print("---用例1执行----")

class TestCase():
    @pytest.mark.flaky(reruns=3,rerun_delay=1)
    def test_02(self):
        print("---用例2执行---")

    @pytest.mark.run(order=3)
    def test_03(self):
        print("---用例3执行----")
