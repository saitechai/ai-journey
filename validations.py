#validations.py
import re

def is_valid_phone(phone):
    return bool(re.fullmatch(r"[6-9]\d{9}" ,phone))
def is_valid_email(email):
    return bool(re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", email))


