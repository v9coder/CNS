# import hashlib

# def calculate_sha1(message):
#     """Calculate SHA-1 hash of a message"""
#     sha1_hash = hashlib.sha1()                 # Create SHA-1 hash object
#     sha1_hash.update(message.encode('utf-8'))  # Convert message to bytes
#     return sha1_hash.hexdigest()               # Return hex representation

# def main():
#     print("=== SHA-1 Hash Calculator ===\n")
    
#     # Ask the user for input
#     message = input("Enter a message to hash: ").strip()
    
#     # Calculate SHA-1 hash
#     sha1_result = calculate_sha1(message)
    
#     # Display results
#     print("\n--- Result ---")
#     print(f"Message: '{message}'")
#     print(f"SHA-1 Hash: {sha1_result}")
#     print(f"Hash Length: {len(sha1_result)} characters")

# if __name__ == "__main__":
#     main()

def left_rotate(n, b):
    """Left rotate a 32-bit integer n by b bits."""
    return ((n << b) | (n >> (32 - b))) & 0xffffffff


def sha1(message):
    """Manual implementation of SHA-1 hash function."""
    # Convert message to bytes
    message = message.encode('utf-8')

    # Step 1: Pre-processing (padding)
    original_length = len(message) * 8  #converted bytes to bits by multiplying it with 8
    message += b'\x80'  # Append the bit '1' (10000000)
    
    # Append '0' bits until message length ≡ 448 mod 512
    while (len(message) * 8) % 512 != 448:
        message += b'\x00'
    
    # Append original length as a 64-bit big-endian integer
    message += original_length.to_bytes(8, 'big')

    # Step 2: Initialize hash values (H0–H4)
    h0 = 0x67452301
    h1 = 0xEFCDAB89
    h2 = 0x98BADCFE
    h3 = 0x10325476
    h4 = 0xC3D2E1F0

    # Step 3: Process the message in successive 512-bit chunks
    for i in range(0, len(message), 64):
        chunk = message[i:i+64]
        w = [0] * 80

        # Break chunk into sixteen 32-bit big-endian words
        for j in range(16):
            w[j] = int.from_bytes(chunk[j*4:j*4+4], 'big')

        # Extend the 16 words into 80 words
        for j in range(16, 80):
            w[j] = left_rotate(w[j-3] ^ w[j-8] ^ w[j-14] ^ w[j-16], 1)

        # Initialize working variables
        a, b, c, d, e = h0, h1, h2, h3, h4

        # Main loop
        for j in range(80):
            if 0 <= j <= 19:
                f = (b & c) | ((~b) & d)
                k = 0x5A827999
            elif 20 <= j <= 39:
                f = b ^ c ^ d
                k = 0x6ED9EBA1
            elif 40 <= j <= 59:
                f = (b & c) | (b & d) | (c & d)
                k = 0x8F1BBCDC
            else:
                f = b ^ c ^ d
                k = 0xCA62C1D6

            temp = (left_rotate(a, 5) + f + e + k + w[j]) & 0xffffffff
            e = d
            d = c
            c = left_rotate(b, 30)
            b = a
            a = temp

        # Add this chunk's hash to result so far
        h0 = (h0 + a) & 0xffffffff
        h1 = (h1 + b) & 0xffffffff
        h2 = (h2 + c) & 0xffffffff
        h3 = (h3 + d) & 0xffffffff
        h4 = (h4 + e) & 0xffffffff

    # Step 4: Produce the final hash value (big-endian)
    digest = (h0 << 128) | (h1 << 96) | (h2 << 64) | (h3 << 32) | h4
    return f"{digest:040x}"


def main():
    message = input("Enter a message to hash: ").strip()
    result = sha1(message)
    print("\n--- Result ---")
    print(f"Message: '{message}'")
    print(f"SHA-1 Hash: {result}")
    print(f"Hash Length: {len(result)} characters")


if __name__ == "__main__":
    main()
