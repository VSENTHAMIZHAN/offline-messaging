from nacl.public import PrivateKey
import os

KEY_DIR = "keys"

def generate_keys():
    if not os.path.exists(KEY_DIR):
        os.mkdir(KEY_DIR)
    key_path = os.path.join(KEY_DIR, "private.key")
    if not os.path.exists(key_path):
        key = PrivateKey.generate()
        with open(key_path, "wb") as f:
            f.write(bytes(key))

def load_keys():
    with open(os.path.join(KEY_DIR, "private.key"), "rb") as f:
        return f.read()
