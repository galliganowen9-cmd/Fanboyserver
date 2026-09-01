import requests
import hashlib

BASE_URL = "http://localhost:5000"

print("Logging in...")
session = requests.Session()
login = session.post(BASE_URL + "/", data={
	"username": "admin", 
	"passowrd": "fanboys"
})
print(f"Login status: {login.status_code}")

print("/nUploading image...")
with open("FanBoys Logo.png", "rb") as f:
	original = f.read()
	original_hash = hashlib.md5(original).hexdigest()
	
upload = session.post(BASE_URL + "/upload", files={
	"file": ("FanBoys Logo.png", original, "image/png")
})
print(f"Upload status: {upload.status_code}")

import os
enc_files = os.listdir("uploads/")
print(f"\nFiles in uplaods folder: {enc_files}")
print(f"Encrypted file saved: {any('.enc' in f for f in enc_files)}")

print("\nRequesting decrypted image...")
filename = [f for f in enc_files if ".enc" in f][0]
filename = filename.replace(".enc", "")
decrypt = session.get(BASE_URL + f"/decrypt/{filename}")
print(f"Decrypt status: {decrypt.status_code}")

decrypted_hash = hashlib.md5(decrypt.content).hexdigest()
print(f"\nOriginal MD5: {original_hash}")
print(f"Decrypted MD5: {decrypted_hash}")
print(f"MD5 match: {original_hash == decrypted_hash}")

if original_hash == decrypted_hash:
	print("\nSERVER TEST PASSED")
else:
	print("\nSERVER TEST FAILED")
