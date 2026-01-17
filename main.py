#!/usr/bin/env python3
"""
Main execution script for the Educational Keylogger.
This script initializes the keylogger and starts monitoring for keystrokes.
"""

import sys
from keylogger import Keylogger
import config

def main():
    """Main function to start the keylogger."""
    print("🎓 Starting Educational Keylogger...")
    
    # Initialize the keylogger
    logger = Keylogger()
    
    try:
        # Start monitoring for keystrokes
        logger.start()
        print("🔑 Keylogger is now running. Press ESC to stop.")
        
        # Wait for the user to stop the keylogger
        logger.join()  # This will block until the keylogger is stopped
    except KeyboardInterrupt:
        print("\n🛑 Keylogger stopped by user.")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
    finally:
        logger.stop()  # Ensure the logger is stopped on exit
        print("✅ Keylogger has been stopped.")

if __name__ == "__main__":
    main()