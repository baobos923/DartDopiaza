# test_dartdopiaza.py
"""
Tests for DartDopiaza module.
"""

import unittest
from dartdopiaza import DartDopiaza

class TestDartDopiaza(unittest.TestCase):
    """Test cases for DartDopiaza class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DartDopiaza()
        self.assertIsInstance(instance, DartDopiaza)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DartDopiaza()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
