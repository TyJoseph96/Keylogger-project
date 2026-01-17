import unittest
from src.keylogger import Keylogger

class TestKeylogger(unittest.TestCase):
    def setUp(self):
        self.keylogger = Keylogger()

    def test_initialization(self):
        self.assertIsNotNone(self.keylogger)
        self.assertFalse(self.keylogger.is_running)

    def test_start_monitoring(self):
        self.keylogger.start()
        self.assertTrue(self.keylogger.is_running)

    def test_stop_monitoring(self):
        self.keylogger.start()
        self.keylogger.stop()
        self.assertFalse(self.keylogger.is_running)

    def test_log_buffer(self):
        self.keylogger.start()
        self.keylogger.log_key('a')
        self.assertIn('a', self.keylogger.log_buffer)
        self.keylogger.stop()

    def test_get_status(self):
        status = self.keylogger.get_status()
        self.assertIsInstance(status, dict)
        self.assertIn('is_running', status)

if __name__ == '__main__':
    unittest.main()