import pytest


@pytest.fixture
def db():
    print("start to link to db")
    yield db
    print("start to stop to link the db")
@pytest.fixture
def init_function():
    print("this is a conf")
    a = 'conf'
    yield print("this is a behind")