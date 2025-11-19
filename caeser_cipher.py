def caesar_cipher(text, shift):
    result = ""

    for char in text:
        if char.isalpha():  # check if the character is a letter
            # Choose base depending on uppercase or lowercase
            base = ord('A') if char.isupper() else ord('a')
            # Shift the character and wrap around the alphabet using modulo
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            # Leave non-alphabet characters unchanged
            result += char
    return result


# --- Example usage ---
plaintext = input("Enter text to encrypt: ")
shift = int(input("Enter shift value: "))

encrypted = caesar_cipher(plaintext, shift)
print(f"\nEncrypted text: {encrypted}")

# Decrypt by shifting in the opposite direction
decrypted = caesar_cipher(encrypted, -shift)
print(f"Decrypted text: {decrypted}")
