# Diya Gawande
# 3/24/25

import collections
import string

# Standard letter frequency (English)
FREQUENCY_ORDER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def get_letter_frequencies(text):
    """Analyze letter frequency in the given text."""
    text = text.upper()
    letter_counts = collections.Counter(filter(str.isalpha, text))  # Count only letters
    sorted_letters = [letter for letter, _ in letter_counts.most_common()]

    return sorted_letters


def create_mapping(ciphertext):
    """Attempt to create a mapping based on frequency analysis."""
    cipher_frequencies = get_letter_frequencies(ciphertext)

    # Create initial substitution mapping based on frequency order
    mapping = {}
    for i, letter in enumerate(cipher_frequencies):
        if i < len(FREQUENCY_ORDER):
            mapping[letter] = FREQUENCY_ORDER[i]

    return mapping


def decrypt_text(ciphertext, mapping):
    """Replace characters in ciphertext using the letter mapping."""
    decrypted_text = ""
    for char in ciphertext:
        if char.upper() in mapping:
            new_char = mapping[char.upper()]
            decrypted_text += new_char.lower() if char.islower() else new_char.upper()
        else:
            decrypted_text += char  # Keep spaces and punctuation unchanged

    return decrypted_text


def main():
    """Main function to prompt user and decrypt the message."""
    ciphertext = input("Enter ciphertext to hack: ").strip()

    print("\nAttempting to break cipher...\n")

    letter_mapping = create_mapping(ciphertext)
    decrypted_message = decrypt_text(ciphertext, letter_mapping)

    print("\nLetter Mapping:")
    for cipher_letter, plain_letter in letter_mapping.items():
        print(f"{cipher_letter} → {plain_letter}")

    print("\nDecrypted Message:")
    print(decrypted_message)


if __name__ == "__main__":
    main()
