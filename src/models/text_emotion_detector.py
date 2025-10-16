from textblob import TextBlob
import re

class TextEmotionDetector:
    """
    Text-based emotion detection without OpenCV
    Works purely from text analysis
    """
    
    def __init__(self):
        self.emotion_keywords = {
            'joy': ['happy', 'joy', 'excited', 'wonderful', 'great', 'fantastic', 'amazing', 'delighted', 'cheerful', 'pleased'],
            'sadness': ['sad', 'unhappy', 'depressed', 'miserable', 'sorrowful', 'gloomy', 'melancholy', 'down', 'blue'],
            'anger': ['angry', 'mad', 'furious', 'irritated', 'annoyed', 'frustrated', 'rage', 'upset'],
            'fear': ['afraid', 'scared', 'fearful', 'anxious', 'worried', 'nervous', 'terrified', 'frightened'],
            'surprise': ['surprised', 'amazed', 'astonished', 'shocked', 'stunned', 'unexpected'],
            'disgust': ['disgusted', 'repulsed', 'revolted', 'sick'],
            'love': ['love', 'adore', 'cherish', 'treasure', 'devoted', 'affection'],
            'loneliness': ['lonely', 'alone', 'isolated', 'abandoned', 'solitary', 'empty']
        }
    
    def analyze_text(self, text):
        """Analyze emotions from text"""
        text_lower = text.lower()
        
        # Sentiment analysis
        blob = TextBlob(text)
        sentiment = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Emotion detection
        emotion_scores = {}
        for emotion, keywords in self.emotion_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            emotion_scores[emotion] = score
        
        # Get dominant emotion
        if max(emotion_scores.values()) == 0:
            dominant_emotion = 'neutral'
            confidence = 50
        else:
            dominant_emotion = max(emotion_scores, key=emotion_scores.get)
            total_emotions = sum(emotion_scores.values())
            confidence = (emotion_scores[dominant_emotion] / total_emotions) * 100
        
        # Calculate wellness score
        positive_emotions = emotion_scores.get('joy', 0) + emotion_scores.get('love', 0)
        negative_emotions = (
            emotion_scores.get('sadness', 0) + 
            emotion_scores.get('anger', 0) + 
            emotion_scores.get('fear', 0) +
            emotion_scores.get('loneliness', 0)
        )
        
        wellness_score = max(0, min(100, (sentiment + 1) * 50 - (negative_emotions * 10)))
        
        # Determine risk level
        if negative_emotions > 3 or emotion_scores.get('loneliness', 0) > 0:
            risk_level = "Higher Risk"
        elif negative_emotions > 1 or sentiment < 0:
            risk_level = "Moderate Risk"
        else:
            risk_level = "Low Risk"
        
        return {
            'dominant_emotion': dominant_emotion,
            'confidence': confidence,
            'sentiment_score': sentiment,
            'subjectivity': subjectivity,
            'emotion_scores': emotion_scores,
            'wellness_score': wellness_score,
            'risk_level': risk_level
        }

# Test
if __name__ == "__main__":
    detector = TextEmotionDetector()
    
    test_texts = [
        "I am very happy and excited today!",
        "I feel lonely and sad all the time",
        "I am angry and frustrated with everything"
    ]
    
    for text in test_texts:
        result = detector.analyze_text(text)
        print(f"\nText: '{text}'")
        print(f"Emotion: {result['dominant_emotion']}")
        print(f"Risk: {result['risk_level']}")
        print(f"Wellness: {result['wellness_score']:.1f}%")