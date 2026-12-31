from app import is_valid_email, is_valid_username


def test_username():
    assert is_valid_username("amina1")
    assert not is_valid_username("a!")


def test_email():
    assert is_valid_email("a@b.com")
    assert not is_valid_email("abc")
    
