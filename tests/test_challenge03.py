import unittest

from cryptopals.set01.challenge03 import find_single_byte_xor_key
from cryptopals.utils import english_score, single_byte_xor

# Our own sample text, so the tests do not reveal the challenge's answer.
PLAINTEXT = b"the quick brown fox jumps over the lazy dog and runs into the forest"


class Challenge03Tests(unittest.TestCase):
    def test_xor_reverses_itself(self):
        self.assertEqual(single_byte_xor(single_byte_xor(PLAINTEXT, 42), 42), PLAINTEXT)

    def test_english_scores_higher_than_noise(self):
        self.assertGreater(english_score(b"hello world"), english_score(bytes([0, 255, 1])))

    def test_recovers_key_for_several_keys(self):
        for key in (1, 42, 88, 200, 255):
            with self.subTest(key=key):
                ciphertext = single_byte_xor(PLAINTEXT, key).hex()
                self.assertEqual(find_single_byte_xor_key(ciphertext), key)

    def test_challenge_message_is_readable(self):
        ciphertext = "1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736"
        key = find_single_byte_xor_key(ciphertext)
        message = single_byte_xor(bytes.fromhex(ciphertext), key)
        # Check that it decodes as printable ASCII without asserting the answer.
        self.assertTrue(message.decode("ascii").isprintable())
