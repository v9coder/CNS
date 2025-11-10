from PIL import Image
import os
import sys

def process_image(input_path, output_path, key):
    try:
        img = Image.open(input_path).convert("RGB")
        width, height = img.size
        pixels = img.load()

        print(f"\nProcessing '{os.path.basename(input_path)}' ({width}x{height})...")

        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                pixels[x, y] = (r ^ key, g ^ key, b ^ key)

            if width > 100 and x % (width // 10) == 0:
                print(f"{(x / width) * 100:.0f}% done...")

        img.save(output_path)
        print(f"\nSaved: {output_path}\n")

    except FileNotFoundError:
        print("Error: Input file not found. Check the path and filename.")
    except Exception as e:
        print("Unexpected Error:", e)


def main():
    print("=== IMAGE ENCRYPTION & DECRYPTION TOOL ===")
    print("1. Encrypt an Image")
    print("2. Decrypt an Image")
    print("3. Exit")

    while True:
        choice = input("\nEnter choice (1/2/3): ").strip()

        if choice == "1" or choice == "2":
            input_path = input("Enter input image path: ").strip()
            output_path = input("Enter output image name (with extension): ").strip()
            
            try:
                key = int(input("Enter key (0–255): ").strip())
                if not (0 <= key <= 255):
                    print("Invalid key! Must be between 0 and 255.")
                    continue
            except ValueError:
                print("Invalid input! Please enter a numeric key.")
                continue

            process_image(input_path, output_path, key)

        elif choice == "3":
            print("Exiting... Goodbye!")
            sys.exit()

        else:
            print("Invalid choice! Enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
