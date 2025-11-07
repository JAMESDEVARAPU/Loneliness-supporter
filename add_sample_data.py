import sys
import os
sys.path.append('src')
from database import Database

# Create database and add sample data
db = Database()

# Sample data for user123
sample_analyses = [
    ("user123", "I feel lonely today", {"risk_level": "Higher Risk", "confidence": 85, "probabilities": {"low": 10, "moderate": 20, "high": 70}}, "english"),
    ("user123", "Having a good day with family", {"risk_level": "Low Risk", "confidence": 90, "probabilities": {"low": 80, "moderate": 15, "high": 5}}, "english"),
    ("user123", "Feeling a bit sad", {"risk_level": "Moderate Risk", "confidence": 75, "probabilities": {"low": 30, "moderate": 50, "high": 20}}, "english")
]

sample_moods = [
    ("user123", 3, ["sad", "lonely"], "2024-01-15"),
    ("user123", 7, ["happy", "content"], "2024-01-16"),
    ("user123", 5, ["calm"], "2024-01-17")
]

# Add sample data
for analysis in sample_analyses:
    db.save_analysis(*analysis)

for mood in sample_moods:
    db.save_mood(*mood)

print("Sample data added successfully!")
print("You can now generate a report for user ID: user123")