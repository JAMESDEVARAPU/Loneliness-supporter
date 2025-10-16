import numpy as np
import torch
from transformers import BertTokenizer, BertForSequenceClassification
from sentence_transformers import SentenceTransformer
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
import joblib
import os
from textblob import TextBlob
import re

class AdvancedLonelinessDetector:
    """
    Advanced multi-model ensemble for loneliness detection
    Combines multiple ML approaches for highest accuracy
    """
    
    def __init__(self):
        # Initialize sentence transformer for semantic understanding
        self.sentence_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Initialize multiple classifiers
        self.rf_model = RandomForestClassifier(n_estimators=200, max_depth=15, random_state=42)
        self.gb_model = GradientBoostingClassifier(n_estimators=100, random_state=42)
        self.svm_model = SVC(kernel='rbf', probability=True, random_state=42)
        self.mlp_model = MLPClassifier(hidden_layer_sizes=(100, 50), max_iter=500, random_state=42)
        
        # Feature extractors
        self.vectorizer = TfidfVectorizer(max_features=200, ngram_range=(1, 3))
        self.scaler = StandardScaler()
        
        self.is_trained = False
        
    def extract_linguistic_features(self, text):
        """Extract advanced linguistic features from text"""
        features = []
        
        # Sentiment analysis
        blob = TextBlob(text)
        sentiment_polarity = blob.sentiment.polarity
        sentiment_subjectivity = blob.sentiment.subjectivity
        
        # Text statistics
        word_count = len(text.split())
        char_count = len(text)
        avg_word_length = char_count / max(word_count, 1)
        
        # Negative emotion words
        negative_words = ['lonely', 'alone', 'sad', 'depressed', 'hopeless', 'isolated', 
                         'abandoned', 'empty', 'worthless', 'anxious', 'stressed']
        negative_count = sum(1 for word in negative_words if word in text.lower())
        
        # Positive emotion words
        positive_words = ['happy', 'content', 'peaceful', 'calm', 'excited', 'grateful',
                         'joyful', 'blessed', 'wonderful', 'great', 'good']
        positive_count = sum(1 for word in positive_words if word in text.lower())
        
        # Exclamation and question marks
        exclamation_count = text.count('!')
        question_count = text.count('?')
        
        # First person pronouns (indicator of self-focus)
        first_person = len(re.findall(r'\b(i|me|my|mine|myself)\b', text.lower()))
        
        features.extend([
            sentiment_polarity,
            sentiment_subjectivity,
            word_count,
            avg_word_length,
            negative_count,
            positive_count,
            exclamation_count,
            question_count,
            first_person,
            negative_count - positive_count  # Net negativity
        ])
        
        return np.array(features)
    
    def create_enhanced_training_data(self):
        """Create comprehensive training dataset with diverse examples"""
        texts = [
            # High Risk - Deep loneliness and depression (25 samples)
            "I feel so lonely and isolated nobody cares about me at all",
            "I am alone all the time and feel completely abandoned by everyone",
            "Nobody visits me I feel hopeless and empty inside every single day",
            "I have no friends and family ignores me completely I am worthless",
            "Life feels meaningless I am always alone and deeply depressed",
            "I feel abandoned by everyone no one understands my pain",
            "I am so lonely I cannot take it anymore nobody talks to me",
            "Nobody talks to me I feel worthless alone and forgotten",
            "I am isolated and depressed all the time with no one to turn to",
            "I feel empty and hopeless nobody cares if I exist or disappear",
            "My life is meaningless I am completely alone in this world",
            "I am ignored by everyone feeling abandoned and hopeless",
            "Loneliness is killing me slowly I have absolutely no one",
            "I feel like nobody wants me around I am so isolated from everyone",
            "Depression and loneliness consume me daily I see no hope",
            "I want to end this loneliness but I have no way out",
            "Every day is the same lonely darkness with no light ahead",
            "I feel rejected by society isolated and completely alone",
            "Nobody understands my pain I am suffering in silence alone",
            "I have lost all hope feeling abandoned and worthless",
            "My existence means nothing I am alone and forgotten",
            "I cry every day from loneliness nobody cares about me",
            "I am drowning in loneliness with no one to save me",
            "I feel invisible to everyone around me so isolated",
            "I have given up hope of ever feeling connected again",
            
            # Moderate Risk - Some concern but manageable (25 samples)
            "I feel sad sometimes and miss my family when they are away",
            "I am bored and a bit anxious about being alone today",
            "I feel stressed and worried about my current situation",
            "Sometimes I feel tired and a little bit lonely",
            "I am concerned about my health and feel somewhat anxious",
            "I feel a bit down today and miss having people around",
            "I am worried and feel somewhat isolated from others",
            "I get sad when I am alone for too long without company",
            "I feel stressed about not seeing my friends very often",
            "I am anxious and feel disconnected from people sometimes",
            "I miss having company and feel a bit lonely at times",
            "I feel down and wish I had more social contact with others",
            "I am worried about being alone too much these days",
            "Sometimes I feel sad and disconnected from the people around me",
            "I feel bored and wish I had more activities to do",
            "I am feeling a bit low today missing human interaction",
            "I wish I could talk to someone right now feeling isolated",
            "I am having a hard time adjusting to being alone",
            "I feel uncertain and a bit lonely in this new situation",
            "I miss my old social life feeling somewhat disconnected",
            "I am struggling with loneliness on and off these days",
            "I feel anxious when I spend too much time by myself",
            "I wish I had more friends to talk to regularly",
            "I feel sad when I think about how much time I spend alone",
            "I am concerned about my mental health feeling isolated lately",
            
            # Low Risk - Positive and content (25 samples)
            "I am happy and content with my life today feeling blessed",
            "I feel peaceful and calm everything is going really good",
            "I am excited about meeting my friends tomorrow can't wait",
            "Life is beautiful I feel grateful and truly blessed every day",
            "I am doing well and feeling very positive about everything today",
            "I feel wonderful and happy with everything in my life right now",
            "I am grateful for my loving family and supportive friends",
            "Today is a great day I feel absolutely amazing and energetic",
            "I am content and peaceful with my life enjoying every moment",
            "I feel blessed and happy about everything I have achieved",
            "I am excited and joyful today looking forward to new experiences",
            "Life is good I feel very positive about my future",
            "I am happy and thankful for what I have in life",
            "I feel great and full of energy ready to embrace the day",
            "I am doing really well and feeling good about myself",
            "Everything is wonderful I feel happy and satisfied",
            "I am in a good mood and feeling very content today",
            "I feel positive and optimistic about life and my future",
            "I am happy and enjoying my day with loved ones",
            "I feel cheerful and blessed today everything is perfect",
            "I love spending time with my family and friends",
            "I am thriving and feeling connected to everyone around me",
            "I feel energized and motivated life is treating me well",
            "I am grateful for another beautiful day full of possibilities",
            "I feel at peace with myself and the world around me"
        ]
        
        # Labels: 0=Low Risk, 1=Moderate Risk, 2=High Risk
        labels = [2]*25 + [1]*25 + [0]*25
        
        return texts, labels
    
    def train(self):
        """Train all models with enhanced features"""
        print("🚀 Starting advanced model training...")
        
        texts, labels = self.create_enhanced_training_data()
        
        # Extract multiple feature types
        print("📊 Extracting semantic embeddings...")
        semantic_features = self.sentence_model.encode(texts)
        
        print("📝 Extracting TF-IDF features...")
        tfidf_features = self.vectorizer.fit_transform(texts).toarray()
        
        print("🔍 Extracting linguistic features...")
        linguistic_features = np.array([self.extract_linguistic_features(text) for text in texts])
        
        # Combine all features
        print("🔗 Combining all features...")
        combined_features = np.hstack([semantic_features, tfidf_features, linguistic_features])
        
        # Scale features
        combined_features_scaled = self.scaler.fit_transform(combined_features)
        
        # Train all models
        print("🤖 Training Random Forest...")
        self.rf_model.fit(combined_features_scaled, labels)
        
        print("🌳 Training Gradient Boosting...")
        self.gb_model.fit(combined_features_scaled, labels)
        
        print("🎯 Training SVM...")
        self.svm_model.fit(combined_features_scaled, labels)
        
        print("🧠 Training Neural Network...")
        self.mlp_model.fit(combined_features_scaled, labels)
        
        self.is_trained = True
        
        # Calculate ensemble accuracy
        predictions = self.predict_ensemble(texts)
        accuracy = sum([1 for pred, true in zip(predictions, labels) if pred['predicted_class'] == true]) / len(labels)
        
        print(f"✅ Training complete!")
        print(f"📊 Ensemble Accuracy: {accuracy * 100:.2f}%")
        print(f"📈 Total training samples: {len(texts)}")
        
        # Test predictions
        self._test_predictions()
        
    def _test_predictions(self):
        """Test model with sample inputs"""
        print("\n🧪 Testing predictions:")
        test_cases = [
            ("I am very happy today", "Should be Low Risk"),
            ("I feel a bit lonely", "Should be Moderate Risk"),
            ("I am completely alone and hopeless", "Should be High Risk"),
        ]
        
        for text, expected in test_cases:
            result = self.predict(text)
            print(f"  '{text}'")
            print(f"  → {result['risk_level']} (Confidence: {result['confidence']:.1f}%) - {expected}")
    
    def predict(self, text):
        """Predict using ensemble of all models"""
        if not self.is_trained:
            self.train()
        
        result = self.predict_ensemble([text])
        return result[0] if isinstance(result, list) else result
    
    def predict_ensemble(self, texts):
        """Ensemble prediction combining all models"""
        if isinstance(texts, str):
            texts = [texts]
        
        # Extract all features
        semantic_features = self.sentence_model.encode(texts)
        tfidf_features = self.vectorizer.transform(texts).toarray()
        linguistic_features = np.array([self.extract_linguistic_features(text) for text in texts])
        
        # Combine and scale
        combined_features = np.hstack([semantic_features, tfidf_features, linguistic_features])
        combined_features_scaled = self.scaler.transform(combined_features)
        
        # Get predictions from all models
        rf_probs = self.rf_model.predict_proba(combined_features_scaled)
        gb_probs = self.gb_model.predict_proba(combined_features_scaled)
        svm_probs = self.svm_model.predict_proba(combined_features_scaled)
        mlp_probs = self.mlp_model.predict_proba(combined_features_scaled)
        
        # Weighted ensemble (give more weight to better performers)
        weights = [0.3, 0.3, 0.2, 0.2]  # RF, GB, SVM, MLP
        ensemble_probs = (
            weights[0] * rf_probs +
            weights[1] * gb_probs +
            weights[2] * svm_probs +
            weights[3] * mlp_probs
        )
        
        results = []
        risk_levels = ['Low Risk', 'Moderate Risk', 'Higher Risk']
        
        for i, probs in enumerate(ensemble_probs):
            predicted_class = np.argmax(probs)
            confidence = probs[predicted_class] * 100
            
            results.append({
                'risk_level': risk_levels[predicted_class],
                'confidence': confidence,
                'probabilities': {
                    'low': probs[0] * 100,
                    'moderate': probs[1] * 100,
                    'high': probs[2] * 100
                },
                'predicted_class': predicted_class,
                'model_agreement': self._calculate_agreement(rf_probs[i], gb_probs[i], svm_probs[i], mlp_probs[i])
            })
        
        return results if len(results) > 1 else results[0]
    
    def _calculate_agreement(self, rf_prob, gb_prob, svm_prob, mlp_prob):
        """Calculate how much models agree on prediction"""
        predictions = [
            np.argmax(rf_prob),
            np.argmax(gb_prob),
            np.argmax(svm_prob),
            np.argmax(mlp_prob)
        ]
        
        most_common = max(set(predictions), key=predictions.count)
        agreement = predictions.count(most_common) / len(predictions) * 100
        
        return agreement
    
    def save_model(self, path='../../data/models/'):
        """Save all trained models"""
        os.makedirs(path, exist_ok=True)
        
        joblib.dump(self.rf_model, f'{path}rf_model.pkl')
        joblib.dump(self.gb_model, f'{path}gb_model.pkl')
        joblib.dump(self.svm_model, f'{path}svm_model.pkl')
        joblib.dump(self.mlp_model, f'{path}mlp_model.pkl')
        joblib.dump(self.vectorizer, f'{path}advanced_vectorizer.pkl')
        joblib.dump(self.scaler, f'{path}scaler.pkl')
        
        print(f"✅ All models saved to {path}")
    
    def load_model(self, path='../../data/models/'):
        """Load all trained models"""
        try:
            self.rf_model = joblib.load(f'{path}rf_model.pkl')
            self.gb_model = joblib.load(f'{path}gb_model.pkl')
            self.svm_model = joblib.load(f'{path}svm_model.pkl')
            self.mlp_model = joblib.load(f'{path}mlp_model.pkl')
            self.vectorizer = joblib.load(f'{path}advanced_vectorizer.pkl')
            self.scaler = joblib.load(f'{path}scaler.pkl')
            self.is_trained = True
            print("✅ All models loaded successfully!")
        except:
            print("⚠️ No saved models found. Training new models...")
            self.train()


# Test the advanced model
if __name__ == "__main__":
    detector = AdvancedLonelinessDetector()
    detector.train()
    
    print("\n" + "="*60)
    print("📝 Interactive Advanced Testing")
    print("="*60)
    
    test_texts = [
        "I am very happy and content with life",
        "I feel a bit sad and lonely today",
        "I am completely isolated and hopeless",
        "Everything is wonderful I love my life",
        "I miss my friends but I'm okay",
        "Nobody cares about me I am alone"
    ]
    
    for text in test_texts:
        result = detector.predict(text)
        print(f"\n📝 Text: '{text}'")
        print(f"🎯 Risk Level: {result['risk_level']}")
        print(f"💯 Confidence: {result['confidence']:.2f}%")
        print(f"🤝 Model Agreement: {result['model_agreement']:.1f}%")
        print(f"📊 Probabilities:")
        print(f"   Low: {result['probabilities']['low']:.1f}% | "
              f"Moderate: {result['probabilities']['moderate']:.1f}% | "
              f"High: {result['probabilities']['high']:.1f}%")