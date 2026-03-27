import os
import hashlib
import hmac
import base64

ITERATIONS = 200_000
SALT_SIZE = 16
KEY_LEN = 32

def hash_password(password: str):
    # generate random salt
    salt = os.urandom(SALT_SIZE)

    # derive key
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        ITERATIONS,
        dklen=KEY_LEN
    )

    # store salt + hash
    stored = base64.b64encode(salt + key).decode()
    return stored


def verify_password(password: str, stored_hash: str):
    data = base64.b64decode(stored_hash)

    salt = data[:SALT_SIZE]
    stored_key = data[SALT_SIZE:]

    new_key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        ITERATIONS,
        dklen=KEY_LEN
    )

    # constant-time compare
    return hmac.compare_digest(new_key, stored_key)


# Example
stored = hash_password("mySecretPassword123")
print("Stored value:", stored)

print("Correct:", verify_password("mySecretPassword123", stored))
print("Wrong:", verify_password("wrongpass", stored))