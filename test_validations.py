#test_validations.py
from validations import is_valid_phone, is_valid_email

def test_valid_phone():
    assert is_valid_phone("8125624900")
def test_valid_email():
    assert is_valid_email("ravi@company.co.in")
def test_invalid_phone():
    assert not is_valid_phone("1125624900")
def test_phone_too_short():
    assert not is_valid_phone("987654321")
def test_invalid_email():
    assert not is_valid_email("saigmail.com")
def test_invalid_email_without_com():
    assert not is_valid_email("sai@gmail")