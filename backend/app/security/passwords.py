import bcrypt


def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")

    if len(password_bytes) > 72:
        raise ValueError("Password exceeds bcrypt limit")

    hashed = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt(rounds=12)
    )

    return hashed.decode("utf-8")


def verify_password(
    password: str,
    stored_hash: str
) -> bool:
    if not password or not stored_hash:
        return False

    if len(password.encode("utf-8")) > 72:
        return False

    if not stored_hash.startswith(
        ("$2a$", "$2b$", "$2y$")
    ):
        return False

    try:
        return bcrypt.checkpw(
            password.encode("utf-8"),
            stored_hash.encode("utf-8")
        )
    except (ValueError, TypeError):
        return False