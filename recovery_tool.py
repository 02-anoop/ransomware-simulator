import os
from cryptography.fernet import Fernet, InvalidToken
from utils import log, derive_key

PASSWORD = "mysecretkey123"

def decrypt_directory(directory, input_password):
    if input_password != PASSWORD:
        log("Wrong password attempt")
        return False, "Wrong password!"

    key = derive_key(input_password)
    fernet = Fernet(key)
    count = 0

    for file in os.listdir(directory):
        if file.endswith(".encrypted"):
            encrypted_path = os.path.join(directory, file)
            original_path = encrypted_path[:-10]

            try:
                with open(encrypted_path, "rb") as f:
                    data = f.read()

                decrypted = fernet.decrypt(data)

                with open(original_path, "wb") as f:
                    f.write(decrypted)

                os.remove(encrypted_path)
                count += 1
                log(f"Decrypted: {file}")

            except InvalidToken:
                return False, "Decryption failed (invalid key)"

    return True, f"{count} files recovered successfully"
