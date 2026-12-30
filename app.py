import os


def is_valid_username(name):
    return name.isalnum() and len(name) >= 3


def is_valid_email(email):
    return "@" in email and "." in email.split("@")[-1]