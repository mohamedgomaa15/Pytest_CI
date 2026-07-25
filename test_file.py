from hello import say_hello
from goodbye import say_goodbye


def test_hello():
    assert say_hello() == "Hello"


def test_goodbye():
    assert say_goodbye() == "Good Bye"
