import sys
sys.path.append('src')
from database import Database
from datetime import datetime, timedelta

# Create database and add comprehensive sample data for medical report testing
db = Database()

# Sample data for user with ID 1 (test@test.com)
user_id = "1"

# Add mood entries showing depression patterns
mood_entries = [
    (user_id, 2, ["sad", "lonely", "hopeless"], "2024-01-01"),
    (user_id, 3, ["anxious", "stressed"], "2024-01-02"),
    (user_id, 1, ["depressed", "empty"], "2024-01-03"),
    (user_id, 4, ["tired", "down"], "2024-01-04"),
    (user_id, 2, ["sad", "isolated"], "2024-01-05"),
    (user_id, 6, ["calm", "content"], "2024-01-06"),
    (user_id, 3, ["worried", "lonely"], "2024-01-07"),
    (user_id, 2, ["hopeless", "abandoned"], "2024-01-08"),
    (user_id, 5, ["peaceful"], "2024-01-09"),
    (user_id, 1, ["depressed", "worthless"], "2024-01-10"),
]

# Add text analyses showing loneliness and depression patterns
text_analyses = [
    (user_id, "I feel so lonely and isolated. Nobody seems to care about me anymore.", 
     {"risk_level": "Higher Risk", "confidence": 92, "probabilities": {"low": 5, "moderate": 15, "high": 80}}, "english"),
    (user_id, "I'm having trouble sleeping and feel empty inside. Life feels meaningless.", 
     {"risk_level": "Higher Risk", "confidence": 88, "probabilities": {"low": 8, "moderate": 20, "high": 72}}, "english"),
    (user_id, "I don't want to get out of bed. Everything feels hopeless.", 
     {"risk_level": "Higher Risk", "confidence": 95, "probabilities": {"low": 3, "moderate": 12, "high": 85}}, "english"),
    (user_id, "I miss my family but they're all busy with their own lives.", 
     {"risk_level": "Moderate Risk", "confidence": 75, "probabilities": {"low": 25, "moderate": 55, "high": 20}}, "english"),
    (user_id, "I feel abandoned and forgotten. No one visits me anymore.", 
     {"risk_level": "Higher Risk", "confidence": 90, "probabilities": {"low": 5, "moderate": 18, "high": 77}}, "english"),
    (user_id, "Today was a bit better. I watched some TV and felt okay.", 
     {"risk_level": "Low Risk", "confidence": 70, "probabilities": {"low": 65, "moderate": 25, "high": 10}}, "english"),
    (user_id, "I can't stop crying. I feel so alone in this world.", 
     {"risk_level": "Higher Risk", "confidence": 93, "probabilities": {"low": 4, "moderate": 13, "high": 83}}, "english"),
    (user_id, "I think about death sometimes. Would anyone even notice if I was gone?", 
     {"risk_level": "Higher Risk", "confidence": 98, "probabilities": {"low": 1, "moderate": 8, "high": 91}}, "english"),
]

# Add the sample data
print("Adding comprehensive medical sample data...")

for mood in mood_entries:
    db.save_mood(*mood)

for analysis in text_analyses:
    db.save_analysis(*analysis)

print(f"Added {len(mood_entries)} mood entries and {len(text_analyses)} text analyses")
print("Medical report test data ready!")
print(f"Generate medical report for user ID: {user_id}")
print("This data shows patterns of:")
print("- Severe depression indicators")
print("- High loneliness risk")
print("- Suicidal ideation concerns")
print("- Need for immediate clinical intervention")