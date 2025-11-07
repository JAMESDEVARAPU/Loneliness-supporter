import sqlite3
import json
from datetime import datetime
from typing import List, Dict

class Database:
    def __init__(self, db_path="wellness_data.db"):
        self.db_path = db_path
        self.init_db()
    
    def init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create tables
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                text TEXT NOT NULL,
                risk_level TEXT NOT NULL,
                confidence REAL NOT NULL,
                probabilities TEXT NOT NULL,
                language TEXT DEFAULT 'english',
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS moods (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                mood_score INTEGER NOT NULL,
                emotions TEXT NOT NULL,
                date TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_analysis(self, user_id: str, text: str, result: dict, language: str = "english"):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO analyses (user_id, text, risk_level, confidence, probabilities, language)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            user_id, text, result['risk_level'], result['confidence'],
            json.dumps(result['probabilities']), language
        ))
        
        conn.commit()
        conn.close()
    
    def save_mood(self, user_id: str, mood_score: int, emotions: List[str], date: str):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO moods (user_id, mood_score, emotions, date)
            VALUES (?, ?, ?, ?)
        ''', (user_id, mood_score, json.dumps(emotions), date))
        
        conn.commit()
        conn.close()
    
    def get_user_report(self, user_id: str) -> Dict:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get analyses
        cursor.execute('''
            SELECT risk_level, confidence, timestamp, text
            FROM analyses WHERE user_id = ?
            ORDER BY timestamp DESC LIMIT 10
        ''', (user_id,))
        analyses = cursor.fetchall()
        
        # Get moods
        cursor.execute('''
            SELECT mood_score, emotions, date, timestamp
            FROM moods WHERE user_id = ?
            ORDER BY timestamp DESC LIMIT 10
        ''', (user_id,))
        moods = cursor.fetchall()
        
        # Get stats
        cursor.execute('''
            SELECT 
                COUNT(*) as total_analyses,
                AVG(confidence) as avg_confidence,
                risk_level,
                COUNT(*) as risk_count
            FROM analyses WHERE user_id = ?
            GROUP BY risk_level
        ''', (user_id,))
        risk_stats = cursor.fetchall()
        
        cursor.execute('''
            SELECT AVG(mood_score) as avg_mood, COUNT(*) as total_moods
            FROM moods WHERE user_id = ?
        ''', (user_id,))
        mood_stats = cursor.fetchone()
        
        conn.close()
        
        return {
            "user_id": user_id,
            "generated_at": datetime.now().isoformat(),
            "recent_analyses": [
                {
                    "risk_level": a[0],
                    "confidence": a[1],
                    "timestamp": a[2],
                    "text_preview": a[3][:50] + "..." if len(a[3]) > 50 else a[3]
                } for a in analyses
            ],
            "recent_moods": [
                {
                    "mood_score": m[0],
                    "emotions": json.loads(m[1]),
                    "date": m[2],
                    "timestamp": m[3]
                } for m in moods
            ],
            "statistics": {
                "risk_distribution": {r[2]: r[3] for r in risk_stats} if risk_stats else {},
                "average_confidence": round(risk_stats[0][1] if risk_stats else 0, 2),
                "total_analyses": sum(r[3] for r in risk_stats) if risk_stats else 0,
                "average_mood": round(mood_stats[0] if mood_stats and mood_stats[0] else 0, 2),
                "total_mood_entries": mood_stats[1] if mood_stats and mood_stats[1] else 0
            }
        }