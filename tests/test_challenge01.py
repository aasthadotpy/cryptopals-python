import unittest

from cryptopals.set01.challenge01 import hex_to_base64


class Challenge01Tests(unittest.TestCase):
    def test_hex_to_base64(self):
        self.assertEqual(hex_to_base64("68656c6c6f"), "aGVsbG8=")

    def test_challenge_example(self):
        hex_input = (
            "49276d206b696c6c696e6720796f757220627261696e206c696b65"
            "206120706f69736f6e6f7573206d757368726f6f6d"
        )
        expected = "SSdtIGtpbGxpbmcgeW91ciBicmFpbiBsaWtlIGEgcG9pc29ub3VzIG11c2hyb29t"
        self.assertEqual(hex_to_base64(hex_input), expected)

    def test_empty_input(self):
        self.assertEqual(hex_to_base64(""), "")

    def test_invalid_hex_raises(self):
        with self.assertRaises(ValueError):
            hex_to_base64("zz")
