import os
import random
import string
import time

OUTPUT_DIR = "/home"
os.makedirs(OUTPUT_DIR, exist_ok=True)

TARGET_SIZE = 20 * 1024 * 1024  # 20 MB in bytes
FILL_STRING = "stop deleting shit "

# Pre-encode once for speed
fill_bytes = FILL_STRING.encode()

while True:
    # Random 8-character filename
    fname = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    path = os.path.join(OUTPUT_DIR, fname + ".txt")

    with open(path, "wb") as f:
        written = 0
        # Write until file reaches 20 MB
        while written < TARGET_SIZE:
            # Write in chunks for speed
            chunk = fill_bytes
            f.write(chunk)
            written += len(chunk)

    print(f"Created {path}")

    time.sleep(1)
