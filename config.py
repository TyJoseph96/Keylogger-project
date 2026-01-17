# Configuration settings for the keylogger project

import os
from pathlib import Path

# Define base directory for the project
BASE_DIR = Path(__file__).resolve().parent

# Directory paths
DATA_DIR = BASE_DIR / 'data'
LOG_DIR = BASE_DIR / 'logs'
KEYS_DIR = BASE_DIR / 'keys'

# File names
ENCRYPTED_LOG_FILE = 'encrypted_log.txt'
KEY_FILE = 'keys.txt'

# Buffer size for logging
BUFFER_SIZE = 1024

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)
KEYS_DIR.mkdir(exist_ok=True, mode=0o700)