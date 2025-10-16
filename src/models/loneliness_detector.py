import re

class LonelinessDetector:
    def __init__(self):
        self.is_trained = True
        print("✅ Simple Loneliness Detector initialized!")
        
    def train(self):
        """No training needed for rule-based system"""
        pass
    
    def predict(self, text):
        """Predict loneliness risk level using keyword analysis"""
        text_lower = text.lower()
        
        # Keywords for different risk levels
        high_risk_keywords = [
            'lonely', 'alone', 'isolated', 'abandoned', 'hopeless', 
            'worthless', 'empty', 'depressed', 'suicide', 'die',
            'nobody cares', 'no friends', 'meaningless', 'desperate'
        ]
        
        moderate_risk_keywords = [
            'sad', 'anxious', 'worried', 'stressed', 'bored', 
            'tired', 'miss', 'concerned', 'down', 'disconnected'
        ]
        
        positive_keywords = [
            'happy', 'good', 'great', 'wonderful', 'blessed', 
            'grateful', 'excited', 'joyful', 'content', 'peaceful',
            'amazing', 'positive', 'cheerful', 'enjoying'
        ]
        
        # Count keyword matches
        high_risk_count = sum(1 for keyword in high_risk_keywords if keyword in text_lower)
        moderate_risk_count = sum(1 for keyword in moderate_risk_keywords if keyword in text_lower)
        positive_count = sum(1 for keyword in positive_keywords if keyword in text_lower)
        
        # Determine risk level
        if high_risk_count >= 2 or (high_risk_count >= 1 and len(text_lower) < 50):
            risk_level = 'Higher Risk'
            confidence = min(95, 60 + (high_risk_count * 10))
            low_prob = 5
            moderate_prob = 15
            high_prob = 80
        elif high_risk_count >= 1 or moderate_risk_count >= 2:
            risk_level = 'Moderate Risk'
            confidence = min(90, 50 + (moderate_risk_count * 10))
            low_prob = 20
            moderate_prob = 60
            high_prob = 20
        elif positive_count >= 1:
            risk_level = 'Low Risk'
            confidence = min(95, 60 + (positive_count * 8))
            low_prob = 80
            moderate_prob = 15
            high_prob = 5
        else:
            # Neutral text
            risk_level = 'Moderate Risk'
            confidence = 50
            low_prob = 40
            moderate_prob = 40
            high_prob = 20
        
        return {
            'risk_level': risk_level,
            'confidence': float(confidence),
            'probabilities': {
                'low': float(low_prob),
                'moderate': float(moderate_prob),
                'high': float(high_prob)
            }
        }

# Test the model
if __name__ == "__main__":
    detector = LonelinessDetector()
    
    print("\n" + "="*50)
    print("📝 Testing Loneliness Detector")
    print("="*50)
    
    test_texts = [
        "I am happy and content today",
        "I feel so lonely and isolated",
        "I am a bit sad and worried",
        "Everything is wonderful and amazing",
        "I feel abandoned and hopeless",
        "I miss my family sometimes"
    ]
    
    for text in test_texts:
        result = detector.predict(text)
        print(f"\nText: '{text}'")
        print(f"Risk: {result['risk_level']} ({result['confidence']:.1f}%)")
        print(f"Probabilities - Low: {result['probabilities']['low']:.0f}%, "
              f"Moderate: {result['probabilities']['moderate']:.0f}%, "
              f"High: {result['probabilities']['high']:.0f}%")