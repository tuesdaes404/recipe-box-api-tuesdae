from werkzeug.security import generate_password_hash, check_password_hash

password = "test-password-123"  # fake password, ONLY for local testing

hash_value = generate_password_hash(password, method="pbkdf2:sha256")
print("Stored hash:", hash_value)

print("Correct password check:",
      check_password_hash(hash_value, "test-password-123"))


print("Wrong password check:",
      check_password_hash(hash_value, "totally-wrong-password"))
