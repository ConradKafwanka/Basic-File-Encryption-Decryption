import os

def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    for char in text:
        if char.isalpha():
            # Determine the base (A or a)
            base = ord('A') if char.isupper() else ord('a')
            if mode == 'encrypt':
                result += chr((ord(char) - base + shift) % 26 + base)
            elif mode == 'decrypt':
                result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char
    return result

def encrypt_file(file_path, shift):
    if not os.path.exists(file_path):
        print("File does not exist.")
        return

    with open(file_path, 'r') as file:
        content = file.read()

    encrypted_content = caesar_cipher(content, shift, 'encrypt')

    # Save as new file with _encrypted suffix
    base, ext = os.path.splitext(file_path)
    encrypted_file = f"{base}_encrypted{ext}"

    with open(encrypted_file, 'w') as file:
        file.write(encrypted_content)

    print(f"File encrypted and saved as: {encrypted_file}")

def decrypt_file(file_path, shift):
    if not os.path.exists(file_path):
        print("File does not exist.")
        return

    with open(file_path, 'r') as file:
        content = file.read()

    decrypted_content = caesar_cipher(content, shift, 'decrypt')

    # Save as new file with _decrypted suffix
    base, ext = os.path.splitext(file_path)
    decrypted_file = f"{base}_decrypted{ext}"

    with open(decrypted_file, 'w') as file:
        file.write(decrypted_content)

    print(f"File decrypted and saved as: {decrypted_file}")

def main():
    print("Basic File Encryption/Decryption using Caesar Cipher")
    mode = input("Enter mode (encrypt/decrypt): ").strip().lower()
    if mode not in ['encrypt', 'decrypt']:
        print("Invalid mode. Choose 'encrypt' or 'decrypt'.")
        return

    file_path = input("Enter the file path: ").strip()
    try:
        shift = int(input("Enter the shift value (1-25): ").strip())
        if not 1 <= shift <= 25:
            print("Shift must be between 1 and 25.")
            return
    except ValueError:
        print("Invalid shift value. Must be an integer.")
        return

    if mode == 'encrypt':
        encrypt_file(file_path, shift)
    elif mode == 'decrypt':
        decrypt_file(file_path, shift)

if __name__ == "__main__":
    main()