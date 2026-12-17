# test_chainnftstaking.py
"""
Tests for ChainNFTStaking module.
"""

import unittest
from chainnftstaking import ChainNFTStaking

class TestChainNFTStaking(unittest.TestCase):
    """Test cases for ChainNFTStaking class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainNFTStaking()
        self.assertIsInstance(instance, ChainNFTStaking)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainNFTStaking()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
