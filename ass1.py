
def caesar_encrypt(text, shift):
    result = ""
    for c in text:
        if c.isupper():
            result += chr((ord(c) - ord('A') + shift) % 26 + ord('A'))
        elif c.islower():
            result += chr((ord(c) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += c
    return result


def monoalphabetic_encrypt(text):
    key = "QWERTYUIOPASDFGHJKLZXCVBNM"
    text = text.upper()
    result = ""
    for c in text:
        if c.isalpha():
            result += key[ord(c) - ord('A')]
        else:
            result += c
    return result


def vigenere_encrypt(text, key):
    result = ""
    text = text.upper()
    key = key.upper()
    j = 0
    for c in text:
        if 'A' <= c <= 'Z':
            result += chr((ord(c) + ord(key[j]) - 2 * ord('A')) % 26 + ord('A'))
            j = (j + 1) % len(key)
        else:
            result += c
    return result


def rail_fence_encrypt(text, rails):
    rail = ['' for _ in range(rails)]
    dir = 1
    row = 0
    for c in text:
        rail[row] += c
        row += dir
        if row == 0 or row == rails - 1:
            dir *= -1
    return ''.join(rail)


def vernam_encrypt(text, key):
    text = text.upper()
    key = key.upper()
    result = ""
    for i in range(len(text)):
        xor_val = (ord(text[i]) - ord('A')) ^ (ord(key[i]) - ord('A'))
        c = chr((xor_val % 26) + ord('A'))
        result += c
    return result


# ------------------ MAIN MENU ------------------
while True:
    print("\n===== Classical Cipher Menu =====")
    print("1. Caesar Cipher")
    print("2. Monoalphabetic Cipher")
    print("3. Vigenère (Polyalphabetic) Cipher")
    print("4. Rail Fence Cipher")
    print("5. Vernam Cipher (One-Time Pad)")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        plaintext = input("Enter plaintext: ")
        shift = int(input("Enter shift value: "))
        ciphertext = caesar_encrypt(plaintext, shift)
        print("\nCaesar Cipher")
        print("Plaintext:", plaintext)
        print("Ciphertext:", ciphertext)

    elif choice == '2':
        plaintext = input("Enter plaintext: ")
        ciphertext = monoalphabetic_encrypt(plaintext)
        print("\nMonoalphabetic Cipher")
        print("Plaintext:", plaintext)
        print("Ciphertext:", ciphertext)

    elif choice == '3':
        plaintext = input("Enter plaintext: ")
        key = input("Enter key: ")
        ciphertext = vigenere_encrypt(plaintext, key)
        print("\nVigenère Cipher")
        print("Plaintext:", plaintext)
        print("Key:", key)
        print("Ciphertext:", ciphertext)

    elif choice == '4':
        plaintext = input("Enter plaintext: ")
        rails = int(input("Enter number of rails: "))
        ciphertext = rail_fence_encrypt(plaintext, rails)
        print("\nRail Fence Cipher")
        print("Plaintext:", plaintext)
        print("Ciphertext:", ciphertext)

    elif choice == '5':
        plaintext = input("Enter plaintext: ").upper()
        key = input("Enter key (same length as plaintext): ").upper()
        if len(key) != len(plaintext):
            print("Error: Key length must match plaintext length!")
        else:
            ciphertext = vernam_encrypt(plaintext, key)
            print("\nVernam Cipher (One-Time Pad)")
            print("Plaintext:", plaintext)
            print("Key:", key)
            print("Ciphertext:", ciphertext)

    elif choice == '6':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please select a valid option.")
