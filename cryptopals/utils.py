"""Helpers shared between challenges."""


def english_score(message: bytes) -> int:
    """Score how much a byte string looks like English text; higher is better.

    Space: +3. Common letters (aeioutrshdln): +2. Other ASCII letters: +1.
    Everything else, including digits and punctuation: -5.
    """
    score = 0

    # Normalize uppercase ASCII letters so H and h receive the same score.
    # Each loop value is still an integer, even when the bytes display as text.
    for byte in message.lower():

        # ord(" ") is 32: compare the byte value with an integer, not a string.
        if byte == ord(" "):
            score += 3
        # Membership in a bytes object checks for an integer byte value.
        elif byte in b"aeioutrshdln":
            score += 2
        elif ord("a") <= byte <= ord("z"):
            score += 1
        else:
            # This rule also penalizes punctuation and digits, not just nonprintable bytes
            score -= 5

    return score


def single_byte_xor(data: bytes, key: int) -> bytes:
    """XOR every byte of data with the same one-byte key."""
    return bytes(b ^ key for b in data)


def break_single_byte_xor(ciphertext: bytes) -> tuple[int, int, bytes]:
    """Try all 256 keys and return (best_score, best_key, best_plaintext)."""
    best_score = float("-inf")
    best_key = 0
    best_plaintext = b""

    for key in range(256):
        candidate = single_byte_xor(ciphertext, key)
        score = english_score(candidate)

        if score > best_score:
            best_score = score
            best_key = key
            best_plaintext = candidate

    return best_score, best_key, best_plaintext
