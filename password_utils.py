from cryptography.fernet import Fernet
import base64
import os
import json

# Generate or load encryption key
def load_key():
    key_file = "secret.key"
    if os.path.exists(key_file):
        return open(key_file, "rb").read()
    else:
        key = Fernet.generate_key()
        with open(key_file, "wb") as f:
            f.write(key)
        return key

fernet = Fernet(load_key())

# Encrypt and decrypt
def encrypt_password(password):
    return fernet.encrypt(password.encode()).decode()

def decrypt_password(encrypted):
    return fernet.decrypt(encrypted.encode()).decode()

# Save passwords to file (encrypted JSON)
def save_passwords(data, filename="secrets.txt"):
    with open(filename, "wb") as f:
        encrypted_data = fernet.encrypt(json.dumps(data).encode())
        f.write(encrypted_data)

# Load passwords
def load_passwords(filename="secrets.txt"):
    if not os.path.exists(filename):
        return {}
    try:
        with open(filename, "rb") as f:
            decrypted = fernet.decrypt(f.read()).decode()
            return json.loads(decrypted)
    except Exception as e:
        print("Decryption error:", e)
        return {}
