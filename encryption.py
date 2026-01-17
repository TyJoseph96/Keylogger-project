class DataEncryption:
    """Class for handling data encryption and decryption."""

    def __init__(self):
        """Initialize the DataEncryption class."""
        from cryptography.fernet import Fernet
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)

    def encrypt_data(self, data: str) -> bytes:
        """Encrypt the given data.

        Args:
            data (str): The data to encrypt.

        Returns:
            bytes: The encrypted data.
        """
        return self.cipher.encrypt(data.encode())

    def decrypt_data(self, encrypted_data: bytes) -> str:
        """Decrypt the given encrypted data.

        Args:
            encrypted_data (bytes): The data to decrypt.

        Returns:
            str: The decrypted data.
        """
        return self.cipher.decrypt(encrypted_data).decode()