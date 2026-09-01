from cryptography.fernet import Fernet
import os
import hashlib

key = open("secret.key", "rb").read()
cipher = Fernet(key)

with open("FanBoys Logo.png", "rb") as f:
	original = f.read()

original_hash = hashlib.md5(original).hexdigest()

encrypted = cipher.encrypt(original)
decrypted = cipher.decrypt(encrypted)

with open("Fanboys_Logo_DECRYPTED.png", "wb") as f:
	f.write(decrypted)
	
decrypted_hash = hashlib.md5(decrypted).hexdigest()

assert original == decrypted
print("Encryption/Decryption works correctly")
print(f"Original size: {len(original)} bytes")
print(f"Encrypted size: {len(encrypted)} bytes")
print(f"Decrypted size: {len(decrypted)} bytes")
print(f"MD5 match: {original_hash == decrypted_hash}")
