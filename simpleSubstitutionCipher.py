# Diya Gawande
# 3/17/25

import random
import string


# Generate a random key by shuffling the alphabet
def generate_random_key():
    alphabet = list(string.ascii_uppercase)  # Get list of uppercase letters
    random.shuffle(alphabet)  # Shuffle the list to create a random substitution key
    return "".join(alphabet)  # Return shuffled list as a string


# Create a mapping dictionary from key
def create_cipher_mapping(key, decrypt=False):
    alphabet = string.ascii_uppercase  # Standard alphabet
    if decrypt:
        return {key[i]: alphabet[i] for i in range(len(alphabet))}  # Reverse mapping for decryption
    return {alphabet[i]: key[i] for i in range(len(alphabet))}  # Forward mapping for encryption


# Function to encrypt or decrypt a message
def substitute_cipher(message, key, decrypt=False):
    mapping = create_cipher_mapping(key, decrypt)  # Get the appropriate mapping based on encrypt/decrypt mode
    result = ""  # Initialize the result string
    for char in message.upper():  # Convert message to uppercase and iterate through characters
        result += mapping.get(char, char)  # Substitute characters based on mapping, keep non-alphabet unchanged
    return result  # Return the final encrypted or decrypted message


# Main function to handle user input and process encryption/decryption
def main():
    choice = input("Select Encrypt (E) or Decrypt (D): ").strip().upper()  # Get user choice
    if choice not in ('E', 'D'):
        print("Invalid choice! Please enter 'E' for Encrypt or 'D' for Decrypt.")  # Validate choice
        return

    message = input("Enter the message: ")  # Get message from user
    use_random = input("Use a random key? (Y/N): ").strip().upper()  # Ask if a random key should be used

    if use_random == 'Y':
        key = generate_random_key()  # Generate a random key if user chooses
        print(f"Generated Key: {key}")  # Display the generated key
    else:
        key = input("Enter a 26-letter key: ").strip().upper()  # Get a user-defined key
        if len(set(key)) != 26 or not key.isalpha():  # Validate key length and uniqueness
            print("Invalid key! Key must be 26 unique letters.")
            return

    if choice == 'E':
        output = substitute_cipher(message, key, decrypt=False)  # Encrypt message
        print(f"Encrypted Message: {output}")  # Display encrypted text
    else:
        output = substitute_cipher(message, key, decrypt=True)  # Decrypt message
        print(f"Decrypted Message: {output}")  # Display decrypted text


# Run the main function when script is executed
if __name__ == "__main__":
    main()
