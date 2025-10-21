def caesar_cipher(text, shift, mode):
    result = ""
    
    if mode == 'decrypt':
        shift = -shift
    
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
          
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
           
            result += char
    return result



print("=== Caesar Cipher Encryption/Decryption ===")

message = input("Enter your message: ")
shift = int(input("Enter shift value (1-25): "))

choice = input("Do you want to encrypt or decrypt? (E/D): ").lower()

if choice == 'e':
    encrypted_text = caesar_cipher(message, shift, 'encrypt')
    print("\nEncrypted Message:", encrypted_text)

elif choice == 'd':
    decrypted_text = caesar_cipher(message, shift, 'decrypt')
    print("\nDecrypted Message:", decrypted_text)

else:
    print("Invalid choice! Please enter E for encrypt or D for decrypt.")