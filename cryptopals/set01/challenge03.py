'''
Set 1, challenge 3:
Single-byte XOR cipher. The hex encoded string:

1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736

has been XOR'd against a single character. Find the key, decrypt the message.
'''

from cryptopals.utils import break_single_byte_xor, single_byte_xor


def find_single_byte_xor_key(ciphertext: str) -> int:

    # Decode the hex representation into the actual encrypted bytes.
    ciphertext_bytes = bytes.fromhex(ciphertext)

    # Try all 256 keys and keep the candidate that looks most like English.
    # See cryptopals/utils.py for the search loop and english_score().
    _, best_key, _ = break_single_byte_xor(ciphertext_bytes)

    return best_key

if __name__ == "__main__":
    ciphertext = input("Enter the hex encoded ciphertext: ")
    key = find_single_byte_xor_key(ciphertext)
    print(single_byte_xor(bytes.fromhex(ciphertext), key))  # The recovered message
    print(key)       # The integer key
    print(chr(key))  # The character with ASCII value of the key
