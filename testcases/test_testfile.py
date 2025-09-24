import time

from testcases.conftest import setup


class TestClass():
    def test_fun(self,setup):

        page = setup
        print(page.title())
        assert page.title() == "hp-optima","title not matched "


