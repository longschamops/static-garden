# test_staticgarden.py
"""
Tests for static-garden module.
"""

import unittest
from staticgarden import static-garden

class Teststatic-garden(unittest.TestCase):
    """Test cases for static-garden class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = static-garden()
        self.assertIsInstance(instance, static-garden)
        
    def test_run_method(self):
        """Test the run method."""
        instance = static-garden()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
