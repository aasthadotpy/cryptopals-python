import tempfile
import unittest
from pathlib import Path

from cryptopals.set01.challenge04 import DATA_FILE, detect_single_byte_xor
from cryptopals.utils import single_byte_xor

PLAINTEXT = b"now that the party is jumping we can all go home"


class Challenge04Tests(unittest.TestCase):
    def test_finds_encrypted_line_among_noise(self):
        lines = [
            bytes((i * 37 + j * 11) % 256 for j in range(len(PLAINTEXT))).hex()
            for i in range(5)
        ]
        lines.insert(3, single_byte_xor(PLAINTEXT, 77).hex())

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "lines.txt"
            path.write_text("\n".join(lines) + "\n\n", encoding="utf-8")
            line_number, key, plaintext = detect_single_byte_xor(path)

        self.assertEqual((line_number, key, plaintext), (4, 77, PLAINTEXT))

    def test_challenge_data_file_is_found(self):
        self.assertTrue(DATA_FILE.is_file())
        line_number, _, plaintext = detect_single_byte_xor()
        # Avoid spoilers: only check that the winner is readable text.
        self.assertGreater(line_number, 0)
        self.assertTrue(plaintext.decode("ascii").strip().isprintable())
