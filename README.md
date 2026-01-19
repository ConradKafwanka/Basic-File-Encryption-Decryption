# Basic File Encryption/Decryption

A simple Python script for encrypting and decrypting text files using the Caesar cipher algorithm.

## Description

This script allows you to encrypt text files by shifting each letter by a specified number of positions in the alphabet. It also provides decryption functionality to restore the original content.

## Features

- Encrypt text files with a Caesar cipher
- Decrypt previously encrypted files
- Simple command-line interface
- Preserves non-alphabetic characters (spaces, punctuation, etc.)

## Requirements

- Python 3.x

## Usage

1. Run the script:
   ```
   python "Basic File Encryption Decryption.py"
   ```

2. Choose the operation:
   - Type `encrypt` to encrypt a file
   - Type `decrypt` to decrypt a file

3. Enter the file path (e.g., `C:\Users\Documents\Basic File Encryption Decryption\test.txt`)

4. Enter the shift value (1-25)

The script will create a new file with the result:
- Encrypted files get `_encrypted` suffix
- Decrypted files get `_decrypted` suffix

## Example

Suppose you have a file `message.txt` with content: "Hello World!"

1. Encrypt with shift 3:
   - Input: encrypt, message.txt, 3
   - Output file: `message_encrypted.txt` with content: "Khoor Zruog!"

2. Decrypt the encrypted file:
   - Input: decrypt, message_encrypted.txt, 3
   - Output file: `message_encrypted_decrypted.txt` with content: "Hello World!"

## Security Note

This uses a basic Caesar cipher, which is not secure for sensitive data. For real-world applications, consider using more advanced encryption methods like AES or Fernet.

## License

This project is for educational purposes only.