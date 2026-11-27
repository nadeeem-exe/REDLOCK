import secrets
import string


MIN_LENGTH = 8
MAX_LENGTH = 64
CHARACTER_GROUPS = (
    string.ascii_lowercase,
    string.ascii_uppercase,
    string.digits,
    string.punctuation,
)
CHARACTER_ALPHABET = "".join(CHARACTER_GROUPS)


def generate_password(length: int) -> str:
    """Generate a password containing at least one character from each group."""
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(f"Password length must be between {MIN_LENGTH} and {MAX_LENGTH}.")

    password_chars = [secrets.choice(group) for group in CHARACTER_GROUPS]
    password_chars.extend(
        secrets.choice(CHARACTER_ALPHABET) for _ in range(length - len(password_chars))
    )
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)
