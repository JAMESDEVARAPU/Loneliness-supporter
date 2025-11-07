import sqlite3
import json
from datetime import datetime, timedelta
from typing import Dict, List
import statistics

class MedicalReportGenerator:
    def __init__(self, db_path="wellness_data.db"):
        self.db_path = db_path
    
    def generate_medical_report(self, user_id: str, days: int = 30) -> Dict:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get user info
        cursor.execute('SELECT name, email, phone FROM users WHERE id = ?', (user_id,))
        user_info = cursor.fetchone()
        
        # Get date range
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        # Get mood entries
        cursor.execute('''
            SELECT mood_score, emotions, date, timestamp
            FROM moods WHERE user_id = ? AND timestamp >= ?
            ORDER BY timestamp DESC
        ''', (user_id, start_date.isoformat()))
        moods = cursor.fetchall()
        
        # Get text analyses
        cursor.execute('''
            SELECT risk_level, confidence, text, timestamp
            FROM analyses WHERE user_id = ? AND timestamp >= ?
            ORDER BY timestamp DESC
        ''', (user_id, start_date.isoformat()))
        analyses = cursor.fetchall()
        
        conn.close()
        
        # Generate comprehensive analysis
        mood_analysis = self._analyze_mood_patterns(moods)
        risk_analysis = self._analyze_risk_patterns(analyses)
        depression_indicators = self._assess_depression_risk(moods, analyses)
        loneliness_indicators = self._assess_loneliness_risk(analyses)
        clinical_recommendations = self._generate_clinical_recommendations(mood_analysis, risk_analysis, depression_indicators, loneliness_indicators)
        
        return {
            "report_metadata": {
                "patient_id": user_id,
                "patient_name": user_info[0] if user_info else "Unknown",
                "contact_email": user_info[1] if user_info else None,
                "contact_phone": user_info[2] if user_info else None,
                "report_period": f"{days} days",
                "report_generated": datetime.now().isoformat(),
                "data_points": len(moods) + len(analyses)
            },
            "mood_analysis": mood_analysis,
            "risk_analysis": risk_analysis,
            "depression_assessment": depression_indicators,
            "loneliness_assessment": loneliness_indicators,
            "clinical_recommendations": clinical_recommendations,
            "raw_data": {
                "mood_entries": len(moods),
                "text_analyses": len(analyses),
                "recent_moods": [{"score": m[0], "emotions": json.loads(m[1]), "date": m[2]} for m in moods[:10]],
                "recent_analyses": [{"risk": a[0], "confidence": a[1], "text_preview": a[2][:100]} for a in analyses[:5]]
            }
        }
    
    def _analyze_mood_patterns(self, moods: List) -> Dict:
        if not moods:
            return {"status": "insufficient_data", "message": "No mood data available"}
        
        scores = [m[0] for m in moods]
        emotions_data = [json.loads(m[1]) for m in moods]
        
        # Mood statistics
        avg_mood = statistics.mean(scores)
        mood_trend = self._calculate_trend(scores)
        
        # Emotion analysis
        all_emotions = []
        for emotions in emotions_data:
            all_emotions.extend(emotions)
        
        emotion_frequency = {}
        for emotion in all_emotions:
            emotion_frequency[emotion] = emotion_frequency.get(emotion, 0) + 1
        
        # Depression indicators from mood
        low_mood_days = len([s for s in scores if s <= 3])
        very_low_mood_days = len([s for s in scores if s <= 2])
        
        return {
            "average_mood": round(avg_mood, 2),
            "mood_range": {"min": min(scores), "max": max(scores)},
            "mood_trend": mood_trend,
            "total_entries": len(moods),
            "low_mood_frequency": {
                "days_below_4": low_mood_days,
                "days_below_3": very_low_mood_days,
                "percentage_low": round((low_mood_days / len(moods)) * 100, 1)
            },
            "emotion_patterns": dict(sorted(emotion_frequency.items(), key=lambda x: x[1], reverse=True)[:10]),
            "concerning_emotions": self._identify_concerning_emotions(emotion_frequency),
            "mood_stability": self._assess_mood_stability(scores)
        }
    
    def _analyze_risk_patterns(self, analyses: List) -> Dict:
        if not analyses:
            return {"status": "insufficient_data", "message": "No analysis data available"}
        
        risk_counts = {"Low Risk": 0, "Moderate Risk": 0, "Higher Risk": 0}
        confidences = []
        
        for analysis in analyses:
            risk_level = analysis[0]
            confidence = analysis[1]
            risk_counts[risk_level] = risk_counts.get(risk_level, 0) + 1
            confidences.append(confidence)
        
        total = len(analyses)
        high_risk_percentage = (risk_counts.get("Higher Risk", 0) / total) * 100
        
        return {
            "total_analyses": total,
            "risk_distribution": {
                "low_risk": {"count": risk_counts.get("Low Risk", 0), "percentage": round((risk_counts.get("Low Risk", 0) / total) * 100, 1)},
                "moderate_risk": {"count": risk_counts.get("Moderate Risk", 0), "percentage": round((risk_counts.get("Moderate Risk", 0) / total) * 100, 1)},
                "high_risk": {"count": risk_counts.get("Higher Risk", 0), "percentage": round(high_risk_percentage, 1)}
            },
            "average_confidence": round(statistics.mean(confidences), 2),
            "risk_trend": self._calculate_risk_trend(analyses),
            "alert_level": "HIGH" if high_risk_percentage > 50 else "MODERATE" if high_risk_percentage > 25 else "LOW"
        }
    
    def _assess_depression_risk(self, moods: List, analyses: List) -> Dict:
        depression_score = 0
        indicators = []
        
        if moods:
            scores = [m[0] for m in moods]
            avg_mood = statistics.mean(scores)
            
            # Low mood indicators
            if avg_mood <= 3:
                depression_score += 3
                indicators.append("Consistently low mood scores (avg: {:.1f}/10)".format(avg_mood))
            elif avg_mood <= 4:
                depression_score += 2
                indicators.append("Below-average mood scores (avg: {:.1f}/10)".format(avg_mood))
            
            # Mood variability
            if len(scores) > 1:
                mood_std = statistics.stdev(scores)
                if mood_std > 2.5:
                    depression_score += 1
                    indicators.append("High mood variability (std: {:.1f})".format(mood_std))
            
            # Negative emotions
            emotions_data = [json.loads(m[1]) for m in moods]
            negative_emotions = ['sad', 'angry', 'anxiety', 'stressed', 'lonely', 'hopeless']
            negative_count = sum(1 for emotions in emotions_data for emotion in emotions if emotion in negative_emotions)
            
            if negative_count > len(moods) * 0.6:
                depression_score += 2
                indicators.append("Frequent negative emotions reported")
        
        if analyses:
            high_risk_count = len([a for a in analyses if a[0] == "Higher Risk"])
            if high_risk_count > len(analyses) * 0.4:
                depression_score += 3
                indicators.append("Frequent high-risk loneliness assessments")
        
        # Risk level assessment
        if depression_score >= 6:
            risk_level = "HIGH"
            recommendation = "Immediate clinical evaluation recommended"
        elif depression_score >= 4:
            risk_level = "MODERATE"
            recommendation = "Clinical consultation advised"
        elif depression_score >= 2:
            risk_level = "MILD"
            recommendation = "Monitor closely, consider counseling"
        else:
            risk_level = "LOW"
            recommendation = "Continue regular monitoring"
        
        return {
            "depression_risk_score": depression_score,
            "risk_level": risk_level,
            "clinical_recommendation": recommendation,
            "indicators": indicators,
            "dsm5_considerations": self._get_dsm5_considerations(depression_score, indicators)
        }
    
    def _assess_loneliness_risk(self, analyses: List) -> Dict:
        if not analyses:
            return {"status": "insufficient_data"}
        
        high_risk_analyses = [a for a in analyses if a[0] == "Higher Risk"]
        moderate_risk_analyses = [a for a in analyses if a[0] == "Moderate Risk"]
        
        loneliness_score = len(high_risk_analyses) * 3 + len(moderate_risk_analyses) * 1
        total_analyses = len(analyses)
        
        # Analyze text patterns for loneliness indicators
        loneliness_keywords = ['lonely', 'alone', 'isolated', 'abandoned', 'nobody', 'empty', 'disconnected']
        keyword_mentions = 0
        
        for analysis in analyses:
            text = analysis[2].lower()
            keyword_mentions += sum(1 for keyword in loneliness_keywords if keyword in text)
        
        return {
            "loneliness_risk_score": loneliness_score,
            "high_risk_episodes": len(high_risk_analyses),
            "moderate_risk_episodes": len(moderate_risk_analyses),
            "risk_percentage": round((len(high_risk_analyses) / total_analyses) * 100, 1),
            "loneliness_keyword_frequency": keyword_mentions,
            "social_isolation_indicators": self._identify_isolation_patterns(analyses),
            "intervention_urgency": "IMMEDIATE" if loneliness_score > 15 else "SOON" if loneliness_score > 8 else "ROUTINE"
        }
    
    def _generate_clinical_recommendations(self, mood_analysis: Dict, risk_analysis: Dict, depression_indicators: Dict, loneliness_indicators: Dict) -> Dict:
        recommendations = {
            "immediate_actions": [],
            "short_term_interventions": [],
            "long_term_care_plan": [],
            "medication_considerations": [],
            "therapy_recommendations": [],
            "lifestyle_interventions": [],
            "monitoring_frequency": "weekly"
        }
        
        # Immediate actions based on risk levels
        if depression_indicators.get("risk_level") == "HIGH" or loneliness_indicators.get("intervention_urgency") == "IMMEDIATE":
            recommendations["immediate_actions"].extend([
                "Schedule urgent psychiatric evaluation",
                "Assess suicide risk",
                "Consider crisis intervention protocols",
                "Notify emergency contacts if available"
            ])
            recommendations["monitoring_frequency"] = "daily"
        
        # Therapy recommendations
        if depression_indicators.get("risk_level") in ["HIGH", "MODERATE"]:
            recommendations["therapy_recommendations"].extend([
                "Cognitive Behavioral Therapy (CBT)",
                "Interpersonal Therapy (IPT)",
                "Consider group therapy for social connection"
            ])
        
        if loneliness_indicators.get("loneliness_risk_score", 0) > 8:
            recommendations["therapy_recommendations"].extend([
                "Social skills training",
                "Community integration programs",
                "Peer support groups"
            ])
        
        # Medication considerations
        if depression_indicators.get("depression_risk_score", 0) >= 6:
            recommendations["medication_considerations"].extend([
                "Evaluate for antidepressant therapy",
                "Consider SSRI/SNRI options",
                "Monitor for side effects and efficacy"
            ])
        
        # Lifestyle interventions
        if mood_analysis.get("average_mood", 10) < 5:
            recommendations["lifestyle_interventions"].extend([
                "Structured daily routine",
                "Regular physical exercise program",
                "Sleep hygiene improvement",
                "Nutritional assessment"
            ])
        
        return recommendations
    
    def _calculate_trend(self, values: List) -> str:
        if len(values) < 3:
            return "insufficient_data"
        
        recent = values[:len(values)//3]
        older = values[-len(values)//3:]
        
        recent_avg = statistics.mean(recent)
        older_avg = statistics.mean(older)
        
        if recent_avg > older_avg + 0.5:
            return "improving"
        elif recent_avg < older_avg - 0.5:
            return "declining"
        else:
            return "stable"
    
    def _calculate_risk_trend(self, analyses: List) -> str:
        if len(analyses) < 5:
            return "insufficient_data"
        
        recent = analyses[:len(analyses)//2]
        older = analyses[len(analyses)//2:]
        
        recent_high_risk = len([a for a in recent if a[0] == "Higher Risk"])
        older_high_risk = len([a for a in older if a[0] == "Higher Risk"])
        
        if recent_high_risk > older_high_risk:
            return "worsening"
        elif recent_high_risk < older_high_risk:
            return "improving"
        else:
            return "stable"
    
    def _identify_concerning_emotions(self, emotion_frequency: Dict) -> List:
        concerning = ['sad', 'angry', 'anxiety', 'stressed', 'lonely', 'hopeless', 'depressed']
        return [emotion for emotion in concerning if emotion in emotion_frequency and emotion_frequency[emotion] > 2]
    
    def _assess_mood_stability(self, scores: List) -> Dict:
        if len(scores) < 3:
            return {"status": "insufficient_data"}
        
        std_dev = statistics.stdev(scores)
        return {
            "standard_deviation": round(std_dev, 2),
            "stability_level": "stable" if std_dev < 1.5 else "moderate_variability" if std_dev < 2.5 else "high_variability"
        }
    
    def _get_dsm5_considerations(self, score: int, indicators: List) -> List:
        considerations = []
        if score >= 6:
            considerations.extend([
                "Major Depressive Episode criteria assessment needed",
                "Evaluate for persistent depressive disorder",
                "Screen for bipolar disorder"
            ])
        elif score >= 4:
            considerations.extend([
                "Adjustment disorder with depressed mood",
                "Subsyndromal depression evaluation"
            ])
        return considerations
    
    def _identify_isolation_patterns(self, analyses: List) -> List:
        patterns = []
        isolation_keywords = ['alone', 'isolated', 'nobody', 'empty', 'disconnected', 'abandoned']
        
        isolation_count = 0
        for analysis in analyses:
            text = analysis[2].lower()
            if any(keyword in text for keyword in isolation_keywords):
                isolation_count += 1
        
        if isolation_count > len(analyses) * 0.5:
            patterns.append("Frequent expressions of social isolation")
        
        return patterns