# import hashlib
# import base64
# from typing import Tuple

# BLOCK_SIZE = 16  # block size in bytes

# def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
#     pad_len = block_size - (len(data) % block_size)
#     return data + bytes([pad_len]) * pad_len

# def pkcs7_unpad(data: bytes) -> bytes:
#     if not data:
#         raise ValueError("Invalid padding (empty).")
#     pad_len = data[-1]
#     if pad_len < 1 or pad_len > BLOCK_SIZE:
#         raise ValueError("Invalid padding length.")
#     if data[-pad_len:] != bytes([pad_len]) * pad_len:
#         raise ValueError("Invalid padding bytes.")
#     return data[:-pad_len]

# def rotate_left_byte(b: int, r: int) -> int:
#     r %= 8
#     return ((b << r) & 0xFF) | (b >> (8 - r))

# def rotate_right_byte(b: int, r: int) -> int:
#     r %= 8
#     return ((b >> r) | ((b << (8 - r)) & 0xFF)) & 0xFF

# def derive_keystream(key_bytes: bytes, counter: int, length: int = BLOCK_SIZE) -> bytes:
#     """
#     Deterministic keystream per-block: SHA256(key || counter) repeated/truncated.
#     """
#     counter_bytes = counter.to_bytes(8, 'big')
#     digest = hashlib.sha256(key_bytes + counter_bytes).digest()
#     if length <= len(digest):
#         return digest[:length]
#     out = digest
#     i = 1
#     while len(out) < length:
#         extra = hashlib.sha256(key_bytes + counter_bytes + i.to_bytes(4, 'big')).digest()
#         out += extra
#         i += 1
#     return out[:length]

# def make_sbox_from_key(key_bytes: bytes) -> Tuple[list, list]:
#     """
#     Create a deterministic S-box (permutation of 0..255) derived from key.
#     Returns (sbox, sbox_inv).
#     """
#     seed = int.from_bytes(hashlib.sha256(key_bytes).digest(), 'big')
#     # Fisher-Yates shuffle using our seed (deterministic)
#     sbox = list(range(256))
#     rnd = __import__("random").Random(seed)
#     for i in range(255, 0, -1):
#         j = rnd.randrange(0, i + 1)
#         sbox[i], sbox[j] = sbox[j], sbox[i]
#     sbox_inv = [0] * 256
#     for i, v in enumerate(sbox):
#         sbox_inv[v] = i
#     return sbox, sbox_inv

# def encrypt_rsx(plaintext: str, password: str) -> str:
#     key_bytes = password.encode('utf-8')
#     sbox, _ = make_sbox_from_key(key_bytes)
#     key_sum = sum(key_bytes) % 8

#     data = plaintext.encode('utf-8')
#     data = pkcs7_pad(data, BLOCK_SIZE)

#     ciphertext = bytearray()
#     blocks = len(data) // BLOCK_SIZE
#     for i in range(blocks):
#         block = bytearray(data[i * BLOCK_SIZE:(i + 1) * BLOCK_SIZE])
#         keystream = derive_keystream(key_bytes, counter=i, length=BLOCK_SIZE)
#         # XOR with keystream
#         for k in range(BLOCK_SIZE):
#             block[k] ^= keystream[k]
#         # rotate each byte left
#         r = (i + key_sum) % 8
#         for k in range(BLOCK_SIZE):
#             block[k] = rotate_left_byte(block[k], r)
#         # substitute
#         for k in range(BLOCK_SIZE):
#             block[k] = sbox[block[k]]
#         ciphertext.extend(block)

#     # return base64 encoded for safe printing / storage
#     return base64.b64encode(bytes(ciphertext)).decode('ascii')

# def decrypt_rsx(ciphertext_b64: str, password: str) -> str:
#     key_bytes = password.encode('utf-8')
#     sbox, sbox_inv = make_sbox_from_key(key_bytes)
#     key_sum = sum(key_bytes) % 8
#     try:
#         ciphertext = base64.b64decode(ciphertext_b64)
#     except Exception as e:
#         raise ValueError("Invalid base64 ciphertext") from e
#     if len(ciphertext) % BLOCK_SIZE != 0:
#         raise ValueError("Invalid ciphertext length.")

#     plaintext_bytes = bytearray()
#     blocks = len(ciphertext) // BLOCK_SIZE
#     for i in range(blocks):
#         block = bytearray(ciphertext[i * BLOCK_SIZE:(i + 1) * BLOCK_SIZE])
#         # inverse substitute
#         for k in range(BLOCK_SIZE):
#             block[k] = sbox_inv[block[k]]
#         # rotate right
#         r = (i + key_sum) % 8
#         for k in range(BLOCK_SIZE):
#             block[k] = rotate_right_byte(block[k], r)
#         # XOR with keystream
#         keystream = derive_keystream(key_bytes, counter=i, length=BLOCK_SIZE)
#         for k in range(BLOCK_SIZE):
#             block[k] ^= keystream[k]
#         plaintext_bytes.extend(block)

#     # unpad and decode
#     plaintext = pkcs7_unpad(bytes(plaintext_bytes))
#     return plaintext.decode('utf-8', errors='replace')

# # Demo
# if __name__ == "__main__":
#     samples = [
#         "Hello World!",
#         "This is a longer message to test multiple blocks. It includes numbers 12345 and symbols !@#",
#         ""
#     ]
#     password = "MySecretPassword123"

#     for msg in samples:
#         print("Original:", msg)
#         c = encrypt_rsx(msg, password)
#         print("Ciphertext (base64):", c)
#         p = decrypt_rsx(c, password)
#         print("Decrypted:", p)
#         print("Match:", p == msg)
#         print("-" * 60)

# def encrypt(msg, key):
#     e=""
#     for c in msg:
#         x=(ord(c)+key)^key
#         e+=chr(x%256)
#     return e

# def decrypt(msg, key):
#     d=""
#     for c in msg:
#         x=(ord(c)^key)-key
#         d+=chr(x%256)
#     return d

# m=input("Message: ")
# k=int(input("Key: "))

# enc=encrypt(m,k)
# print("Encrypted:",enc)
# dec=decrypt(enc,k)
# print("Decrypted:",dec)


def custom_encrypt(msg, key):
    e = ""
    for i, c in enumerate(msg):
        val = ord(c)
        # Alternate the operation each character
        if i % 2 == 0:
            val = (val + key) ^ (key >> 1)
        else:
            val = (val ^ key) + (key % 7)
        e += chr(val % 256)
    return e


def custom_decrypt(msg, key):
    d = ""
    for i, c in enumerate(msg):
        val = ord(c)
        if i % 2 == 0:
            val = (val ^ (key >> 1)) - key
        else:
            val = (val - (key % 7)) ^ key
        d += chr(val % 256)
    return d


# ---------------- MAIN ----------------
message = input("Enter your message: ")
key = int(input("Enter numeric key: "))

encrypted = custom_encrypt(message, key)
print("Encrypted:", encrypted)

decrypted = custom_decrypt(encrypted, key)
print("Decrypted:", decrypted)
