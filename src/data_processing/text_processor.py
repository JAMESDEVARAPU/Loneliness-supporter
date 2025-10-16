import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import spacy

# Download required NLTK data
nltk.download('punkt')
nltk.download('stopwords')

class TextProcessor:
    def __init__(self, language='english'):
        self.language = language
        self.stop_words = set(stopwords.words(language))
        
    def preprocess(self, text):
        """Preprocess text data"""
        # Tokenization
        tokens = word_tokenize(text.lower())
        
        # Remove stopwords
        filtered_tokens = [word for word in tokens if word not in self.stop_words]
        
        return filtered_tokens
    
    def extract_features(self, text):
        """Extract features from text for loneliness detection"""
        # Features like sentiment, emotion keywords, etc.
        loneliness_keywords = ['lonely', 'alone', 'isolated', 'sad', 'empty']
        
        tokens = self.preprocess(text)
        loneliness_score = sum(1 for word in tokens if word in loneliness_keywords)
        
        return {
            'loneliness_score': loneliness_score,
            'word_count': len(tokens)
        }
    