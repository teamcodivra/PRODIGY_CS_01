def caesar_cipher(text, shift):
    """
    Encrypt or decrypt text using the Caesar Cipher.
    Positive shift = encryption
    Negative shift = decryption
    """
    result = ""

    for char in text:
        if char.isalpha():
            # Preserve uppercase and lowercase letters
            start = ord('A') if char.isupper() else ord('a')

            # Shift character and wrap around alphabet
            shifted_char = chr((ord(char) - start + shift) % 26 + start)
            result += shifted_char
        else:
            # Keep spaces, numbers, and special characters unchanged
            result += char

    return result


# Get input from the user
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

# Encrypt the message
encrypted_message = caesar_cipher(message, shift)

# Decrypt the encrypted message
decrypted_message = caesar_cipher(encrypted_message, -shift)

# Display results
print("\nEncrypted message:", encrypted_message)
print("Decrypted message:", decrypted_message)