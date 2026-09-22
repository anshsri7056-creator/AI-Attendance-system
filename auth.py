import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login(username, password):
    stored_user = "@ashish"
    stored_pass = hash_password("cs241072")

    return username == stored_user and hash_password(password) == stored_pass