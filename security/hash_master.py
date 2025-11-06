import hashlib


def hash_master_password(password: str) -> str:
    """Return SHA-256 hashed version of password."""
    return hashlib.sha256(password.encode()).hexdigest()


def verify_master_password(entered_password: str, stored_hash: str) -> bool:
    """Check if entered password's hash matches stored hash."""
    return hash_master_password(entered_password) == stored_hash
