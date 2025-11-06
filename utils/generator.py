import random
import string

def generate_password(length: int = 16) -> str:
    """
    Generate a strong random password.
    Includes uppercase, lowercase, digits, and symbols.
    """

    if length < 8:
        length = 8  # enforce minimum length

    chars = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        "@#$%&*?!"
    )

    # Ensure password has at least one character of each type
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice("@#$%&*?!")
    ]

    # Fill remaining length
    password += [random.choice(chars) for _ in range(length - 4)]

    # Shuffle
    random.shuffle(password)

    return "".join(password)


if __name__ == "__main__":
    print("Sample:", generate_password(16))
