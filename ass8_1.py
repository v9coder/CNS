from PIL import Image
import numpy as np
import random

def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    arr = np.array(img)
    flat = arr.flatten()
    flat = np.array([b ^ key for b in flat], dtype=np.uint8)
    random.seed(key)
    idx = list(range(len(flat)))
    random.shuffle(idx)
    encrypted = flat[idx]
    encrypted = encrypted.reshape(arr.shape)
    enc_img = Image.fromarray(encrypted)
    enc_img.save(output_path)
    print(f"[OK] Strongly Encrypted → {output_path}")

def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    arr = np.array(img)
    flat = arr.flatten()
    random.seed(key)
    idx = list(range(len(flat)))
    random.shuffle(idx)
    inverse = [0] * len(flat)
    for i, j in enumerate(idx):
        inverse[j] = i
    flat = flat[inverse]
    flat = np.array([b ^ key for b in flat], dtype=np.uint8)
    restored = flat.reshape(arr.shape)
    dec_img = Image.fromarray(restored)
    dec_img.save(output_path)
    print(f"[OK] Decrypted → {output_path}")

if __name__ == "__main__":
    while True:
        print("\n====== IMAGE SECURITY SYSTEM ======")
        print("1. Encrypt Image")
        print("2. Decrypt Image")
        print("3. Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            inp = input("Input image: ")
            out = input("Encrypted output: ")
            key = int(input("Key: "))
            encrypt_image(inp, out, key)

        elif ch == "2":
            inp = input("Encrypted image: ")
            out = input("Decrypted output: ")
            key = int(input("Key: "))
            decrypt_image(inp, out, key)

        elif ch == "3":
            print("Goodbye.")
            break

        else:
            print("Invalid choice.")
