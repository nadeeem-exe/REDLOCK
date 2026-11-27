import argparse

from password_core import MAX_LENGTH, MIN_LENGTH, generate_password


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a cryptographically secure password.")
    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=20,
        help=f"password length ({MIN_LENGTH}-{MAX_LENGTH}; default: 20)",
    )
    args = parser.parse_args()

    try:
        password = generate_password(args.length)
    except ValueError as error:
        parser.error(str(error))

    print(password)


if __name__ == "__main__":
    main()
