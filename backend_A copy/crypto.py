from nacl.public import PrivateKey, PublicKey
import os

KEY_DIR = "keys"
PRIVATE_KEY_FILE = os.path.join(KEY_DIR, "private.key")
PUBLIC_KEY_FILE = os.path.join(KEY_DIR, "public.key")

def generate_keys():
    if not os.path.exists(KEY_DIR):
        os.mkdir(KEY_DIR)

    if not os.path.exists(PRIVATE_KEY_FILE):
        private = PrivateKey.generate()
        public = private.public_key

        with open(PRIVATE_KEY_FILE, "wb") as f:
            f.write(bytes(private))

        with open(PUBLIC_KEY_FILE, "wb") as f:
            f.write(bytes(public))

def load_keys():
    with open(PRIVATE_KEY_FILE, "rb") as f:
        private = PrivateKey(f.read())

    with open(PUBLIC_KEY_FILE, "rb") as f:
        public = PublicKey(f.read())

    return private, public
