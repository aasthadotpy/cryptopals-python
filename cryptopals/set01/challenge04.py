'''
Detect single-character XOR
One of the 60-character strings in the file "../challenge-data/4.txt"
has been encrypted by single-character XOR.

Find it.
'''

from pathlib import Path

from cryptopals.utils import break_single_byte_xor

# Resolve the data file relative to this source file, not the working
# directory, so the script works from any folder and on any machine.
DATA_FILE = Path(__file__).resolve().parent.parent / "challenge-data" / "4.txt"


def detect_single_byte_xor(path: Path = DATA_FILE) -> tuple[int, int, bytes]:
    """Return (line_number, key, plaintext) for the most English-looking line."""
    best_score = float("-inf")
    best_line = 0
    best_key = 0
    best_plaintext = b""

    with open(path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            # strip() removes surrounding whitespace, including newline
            hex_string = line.strip()
            if not hex_string:
                continue

            score, key, plaintext = break_single_byte_xor(bytes.fromhex(hex_string))

            # Compare against the best result across the whole file, not just this line.
            if score > best_score:
                best_score = score
                best_line = line_number
                best_key = key
                best_plaintext = plaintext

    return best_line, best_key, best_plaintext


if __name__ == "__main__":
    line_number, key, plaintext = detect_single_byte_xor()
    print(f"Line {line_number}, key {key} ({chr(key)!r})")
    print(plaintext)
