import os
import logging
import hashlib
import base64

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/simulation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log(message):
    print(message)
    logging.info(message)

def derive_key(password):
    return base64.urlsafe_b64encode(
        hashlib.sha256(password.encode()).digest()
    )
