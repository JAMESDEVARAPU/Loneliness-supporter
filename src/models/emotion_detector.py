import cv2
from fer import FER
import numpy as np

class FacialEmotionDetector:
    """
    Real-time facial emotion detection using webcam
    Detects: Happy, Sad, Angry, Fear, Surprise, Neutral, Disgust
    """
    
    def __init__(self):
        self.detector = FER(mtcnn=True)
        self.emotion_history = []
        
    def analyze_image(self, image_path):
        """Analyze emotion from image file"""
        image = cv2.imread(image_path)
        result = self.detector.detect_emotions(image)
        
        if result:
            emotions = result[0]['emotions']
            dominant_emotion = max(emotions, key=emotions.get)
            confidence = emotions[dominant_emotion]
            
            return {
                'dominant_emotion': dominant_emotion,
                'confidence': confidence * 100,
                'all_emotions': {k: v * 100 for k, v in emotions.items()}
            }
        
        return None
    
    def analyze_base64_image(self, base64_string):
        """Analyze emotion from base64 encoded image"""
        import base64
        
        # Decode base64 string
        img_data = base64.b64decode(base64_string.split(',')[1])
        nparr = np.frombuffer(img_data, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        result = self.detector.detect_emotions(image)
        
        if result:
            emotions = result[0]['emotions']
            dominant_emotion = max(emotions, key=emotions.get)
            confidence = emotions[dominant_emotion]
            
            # Calculate mental wellness score
            wellness_score = self._calculate_wellness_score(emotions)
            
            return {
                'dominant_emotion': dominant_emotion,
                'confidence': confidence * 100,
                'all_emotions': {k: v * 100 for k, v in emotions.items()},
                'wellness_score': wellness_score,
                'risk_level': self._get_risk_from_emotions(emotions)
            }
        
        return None
    
    def _calculate_wellness_score(self, emotions):
        """Calculate wellness score from emotions (0-100)"""
        positive_emotions = emotions.get('happy', 0) + emotions.get('surprise', 0) * 0.5
        negative_emotions = (
            emotions.get('sad', 0) + 
            emotions.get('angry', 0) + 
            emotions.get('fear', 0) * 0.8
        )
        
        # Score: 100 = very positive, 0 = very negative
        score = (positive_emotions - negative_emotions + 1) * 50
        return max(0, min(100, score))
    
    def _get_risk_from_emotions(self, emotions):
        """Determine risk level from facial emotions"""
        sadness = emotions.get('sad', 0)
        fear = emotions.get('fear', 0)
        anger = emotions.get('angry', 0)
        happiness = emotions.get('happy', 0)
        
        negative_total = sadness + fear + anger
        
        if negative_total > 0.6 or sadness > 0.5:
            return "Higher Risk"
        elif negative_total > 0.3 or happiness < 0.2:
            return "Moderate Risk"
        else:
            return "Low Risk"


# Test the detector
if __name__ == "__main__":
    detector = FacialEmotionDetector()
    print("✅ Facial Emotion Detector initialized!")