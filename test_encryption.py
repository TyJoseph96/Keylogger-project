import unittest
from src.encryption import DataEncryption

class TestDataEncryption(unittest.TestCase):
    
    def setUp(self):
        self.encryptor = DataEncryption()
        self.test_data = "Educational keylogger test message 🔒"
    
    def test_encryption(self):
        encrypted = self.encryptor.encrypt_data(self.test_data)
        self.assertIsNotNone(encrypted)
        self.assertNotEqual(encrypted, self.test_data, "Encrypted data should not be the same as the original data.")
    
    def test_decryption(self):
        encrypted = self.encryptor.encrypt_data(self.test_data)
        decrypted = self.encryptor.decrypt_data(encrypted)
        self.assertEqual(decrypted, self.test_data, "Decrypted data should match the original data.")
    
    def test_encryption_integrity(self):
        encrypted = self.encryptor.encrypt_data(self.test_data)
        decrypted = self.encryptor.decrypt_data(encrypted)
        self.assertEqual(decrypted, self.test_data, "Integrity check failed: decrypted data does not match original.")
    
if __name__ == '__main__':
    unittest.main()