import os
from cryptography.fernet import Fernet

KEY_PATH = os.path.join(os.path.dirname(__file__), "secret.key")


def generate_key():
    """Generate a new key and save it if not exists."""
    if not os.path.exists(KEY_PATH):
        key = Fernet.generate_key()
        with open(KEY_PATH, "wb") as key_file:
            key_file.write(key)


def load_key():
    """Load the encryption key from file."""
    generate_key()  # Ensure key exists
    with open(KEY_PATH, "rb") as key_file:
        return key_file.read()


# Load key and create Fernet object
fernet = Fernet(load_key())


def encrypt_password(password: str) -> bytes:
    """Encrypt plain text password into bytes."""
    return fernet.encrypt(password.encode())


def decrypt_password(token: bytes) -> str:
    """Decrypt encrypted bytes back to plain text."""
    return fernet.decrypt(token).decode()
