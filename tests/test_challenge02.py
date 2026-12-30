import unittest

from cryptopals.set01.challenge02 import fixed_xor


class Challenge02Tests(unittest.TestCase):
    def test_fixed_xor(self):
        self.assertEqual(fixed_xor("0f00", "f00f"), "ff0f")

    def test_challenge_example(self):
        self.assertEqual(
            fixed_xor(
                "1c0111001f010100061a024b53535009181c",
                "686974207468652062756c6c277320657965",
            ),
            "746865206b696420646f6e277420706c6179",
        )

    def test_leading_zero_bytes_preserved(self):
        self.assertEqual(fixed_xor("00ff", "00ff"), "0000")

    def test_unequal_lengths_raise(self):
        with self.assertRaises(ValueError):
            fixed_xor("0f00", "f0")

    def test_length_compared_after_decoding(self):
        # Same byte count, different text length because of whitespace.
        self.assertEqual(fixed_xor("0f 00", "f00f"), "ff0f")
