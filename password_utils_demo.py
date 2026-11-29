from password_utils import hash_password, verify_password

TEST_PASSWORD = "test-password-123"  # fake password, only for local testing

def main() -> None:
    stored = hash_password(TEST_PASSWORD)
    print("Stored hash:", stored)

    print("Correct password check:",
          verify_password(stored, "test-password-123"))

    print("Wrong password check:",
          verify_password(stored, "totally-wrong-password"))

if __name__ == "__main__":
    main()