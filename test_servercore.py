# test_servercore.py
"""
Tests for servercore module.
"""

import unittest
from servercore import servercore

class Testservercore(unittest.TestCase):
    """Test cases for servercore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = servercore()
        self.assertIsInstance(instance, servercore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = servercore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
