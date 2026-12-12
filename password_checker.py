def is_strong_password(password):
    if len(password) >= 8 and any(char.isdigit() for char in password):
        return False
    return False