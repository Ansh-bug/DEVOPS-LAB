from app import hello_world, welcome_message

def test_hello_world():
    assert hello_world() == "Hello, DevOps!"

def test_hello_world_type():
    assert isinstance(hello_world(), str)

def test_welcome_message():
    assert welcome_message("Ansh") == "Welcome to DevOps, Ansh!"

def test_welcome_message_another_name():
    assert welcome_message("Student") == "Welcome to DevOps, Student!"