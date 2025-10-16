import unittest
import numpy as np
import sys
sys.path.append('../src')

from models.loneliness_detector import LonelinessDetector

class TestLonelinessDetector(unittest.TestCase):
    def setUp(self):
        self.detector = LonelinessDetector()
        
    def test_prediction(self):
        # Create dummy data
        X = np.random.rand(100, 5)
        y = np.random.randint(0, 3, 100)
        
        self.detector.train(X, y)
        
        # Test prediction
        test_features = np.random.rand(5)
        result = self.detector.predict(test_features)
        
        self.assertIn('risk_level', result)
        self.assertIn('confidence', result)

if __name__ == '__main__':
    unittest.main()