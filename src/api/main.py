from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import sys
import os
from datetime import datetime
# Add parent directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import Database
from auth import AuthManager
from medical_report import MedicalReportGenerator

print(f"Loading from: {parent_dir}")

# Import the detector, database, and auth
try:
    from models.loneliness_detector import LonelinessDetector
    loneliness_detector = LonelinessDetector()
    db = Database()
    auth = AuthManager()
    medical_report = MedicalReportGenerator()
    print("Loneliness Detector loaded!")
    print("Database initialized!")
    print("Auth system initialized!")
    print("Medical report system initialized!")
except Exception as e:
    print(f"Error loading components: {e}")
    loneliness_detector = None
    db = None
    auth = None
    medical_report = None

# Initialize FastAPI
app = FastAPI(title="Elderly Loneliness Detection API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class TextAnalysisRequest(BaseModel):
    user_id: str
    text: str
    language: str = "english"

class MoodSubmitRequest(BaseModel):
    user_id: str
    mood_score: int
    emotions: List[str]
    date: str

class RegisterRequest(BaseModel):
    email: Optional[str] = Field(default=None)
    phone: Optional[str] = Field(default=None)
    password: str
    name: Optional[str] = Field(default=None)

class LoginRequest(BaseModel):
    login: str  # email or phone
    password: str

# Routes
@app.get("/")
def root():
    return {
        "message": "Elderly Loneliness Detection API",
        "status": "running",
        "version": "1.0.0"
    }

@app.post("/analyze/text")
def analyze_text(request: TextAnalysisRequest):
    """Analyze text for loneliness risk"""
    try:
        print(f"\nAnalyzing: '{request.text[:50]}...'")
        
        if not loneliness_detector:
            raise HTTPException(status_code=503, detail="Detector not available")
        
        if not request.text or len(request.text.strip()) < 3:
            raise HTTPException(status_code=400, detail="Text too short")
        
        # Perform analysis
        result = loneliness_detector.predict(request.text)
        
        # Recommendations
        recommendations = get_recommendations(result['risk_level'], request.language)
        
        response = {
            "user_id": request.user_id,
            "risk_level": result['risk_level'],
            "confidence": round(result['confidence'], 2),
            "probabilities": {
                "low_risk": round(result['probabilities']['low'], 2),
                "moderate_risk": round(result['probabilities']['moderate'], 2),
                "high_risk": round(result['probabilities']['high'], 2)
            },
            "recommendations": recommendations,
            "analysis": {
                "model_type": "Keyword Analysis",
                "features_used": ["keyword_matching", "sentiment_analysis"]
            },
            "timestamp": datetime.now().isoformat()
        }
        
        # Save to database
        if db:
            db.save_analysis(request.user_id, request.text, result, request.language)
        
        print(f"Result: {result['risk_level']} ({result['confidence']:.1f}%)")
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@app.post("/mood/submit")
def submit_mood(request: MoodSubmitRequest):
    """Submit mood data"""
    try:
        # Save to database
        if db:
            db.save_mood(request.user_id, request.mood_score, request.emotions, request.date)
        
        print(f"Mood saved: {request.mood_score}/10, Emotions: {request.emotions}")
        return {
            "status": "success",
            "message": "Mood saved successfully",
            "data": {
                "user_id": request.user_id,
                "mood_score": request.mood_score,
                "emotions": request.emotions,
                "date": request.date
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "detector_available": loneliness_detector is not None,
        "database_available": db is not None,
        "auth_available": auth is not None,
        "medical_report_available": medical_report is not None
    }

@app.get("/report/{user_id}")
def get_user_report(user_id: str):
    """Generate user report with analysis history and statistics"""
    try:
        if not db:
            raise HTTPException(status_code=503, detail="Database not available")
        
        report = db.get_user_report(user_id)
        return report
        
    except Exception as e:
        print(f"Error generating report: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error generating report: {str(e)}")

@app.post("/auth/register")
def register_user(request: RegisterRequest):
    """Register new user"""
    try:
        if not auth:
            raise HTTPException(status_code=503, detail="Auth system not available")
        
        result = auth.register_user(
            email=request.email,
            phone=request.phone,
            password=request.password,
            name=request.name
        )
        
        if result["success"]:
            return result
        else:
            raise HTTPException(status_code=400, detail=result["message"])
            
    except HTTPException:
        raise
    except Exception as e:
        print(f"Registration error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Registration failed: {str(e)}")

@app.post("/auth/login")
def login_user(request: LoginRequest):
    """Login user"""
    try:
        if not auth:
            raise HTTPException(status_code=503, detail="Auth system not available")
        
        result = auth.login_user(request.login, request.password)
        
        if result["success"]:
            return result
        else:
            raise HTTPException(status_code=401, detail=result["message"])
            
    except HTTPException:
        raise
    except Exception as e:
        print(f"Login error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Login failed: {str(e)}")

@app.get("/medical-report/{user_id}")
def get_medical_report(user_id: str, days: int = 30):
    """Generate comprehensive medical report for healthcare providers"""
    try:
        if not medical_report:
            raise HTTPException(status_code=503, detail="Medical report system not available")
        
        report = medical_report.generate_medical_report(user_id, days)
        return report
        
    except Exception as e:
        print(f"Error generating medical report: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error generating medical report: {str(e)}")

def get_recommendations(risk_level: str, language: str = "english"):
    """Get recommendations"""
    recs = {
        "english": {
            "Low Risk": [
                "Continue maintaining your social connections",
                "Keep engaging in activities you enjoy",
                "Stay physically active"
            ],
            "Moderate Risk": [
                "Try to reach out to family or friends",
                "Join local community activities",
                "Consider adopting a pet for companionship"
            ],
            "Higher Risk": [
                "Please speak with a mental health professional",
                "Contact local support services",
                "Reach out to family members immediately"
            ]
        },
        "hindi": {
            "Low Risk": ["अपने संबंधों को बनाए रखें", "सक्रिय रहें"],
            "Moderate Risk": ["परिवार से संपर्क करें", "समुदाय में शामिल हों"],
            "Higher Risk": ["मानसिक स्वास्थ्य विशेषज्ञ से बात करें"]
        },
        "telugu": {
            "Low Risk": ["మీ సంబంధాలను కొనసాగించండి", "చురుకుగా ఉండండి"],
            "Moderate Risk": ["కుటుంబంతో మాట్లాడండి", "సమాజంలో చేరండి"],
            "Higher Risk": ["మానసిక ఆరోగ్య నిపుణులను సంప్రదించండి"]
        }
    }
    return recs.get(language, recs["english"]).get(risk_level, [])

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("Starting API Server")
    print("="*60)
    print("http://localhost:8000")
    print("http://localhost:8000/docs")
    print("="*60 + "\n")
    
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)