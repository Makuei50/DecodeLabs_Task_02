import unittest
from caesar_cipher import encrypt_char, encrypt_text, decrypt_text

class TestCaesarCipher(unittest.TestCase):

    def test_encrypt_uppercase(self):
        self.assertEqual(encrypt_char("A", 3), "D")

    def test_encrypt_wraps_around(self):
        self.assertEqual(encrypt_char("Y", 3), "B")

    def test_encrypt_lowercase(self):
        self.assertEqual(encrypt_char("a", 3), "d")

    def test_non_letter_unchanged(self):
        self.assertEqual(encrypt_char("!", 3), "!")

    def test_encrypt_text(self):
        self.assertEqual(encrypt_text("Hello, World!", 3), "Khoor, Zruog!")

    def test_decrypt_reverses_encrypt(self):
        original = "Hello, World!"
        encrypted = encrypt_text(original, 5)
        decrypted = decrypt_text(encrypted, 5)
        self.assertEqual(decrypted, original)

    def test_negative_shift(self):
        self.assertEqual(encrypt_char("D", -3), "A")

    def test_empty_string(self):
        self.assertEqual(encrypt_text("", 3), "")

if __name__ == "__main__":
    unittest.main()