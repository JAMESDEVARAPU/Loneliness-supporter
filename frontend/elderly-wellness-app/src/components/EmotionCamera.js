import React, { useState, useRef, useCallback } from 'react';
import Webcam from 'react-webcam';
import axios from 'axios';
import './EmotionCamera.css';

function EmotionCamera({ language }) {
  const webcamRef = useRef(null);
  const [capturing, setCapturing] = useState(false);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [cameraOn, setCameraOn] = useState(false);

  const videoConstraints = {
    width: 640,
    height: 480,
    facingMode: "user"
  };

  const capturePhoto = useCallback(() => {
    const imageSrc = webcamRef.current.getScreenshot();
    if (imageSrc) {
      analyzeEmotion(imageSrc);
    }
  }, [webcamRef]);

  const analyzeEmotion = async (imageBase64) => {
    setLoading(true);
    try {
      const response = await axios.post('http://localhost:8000/analyze/emotion', {
        image: imageBase64,
        user_id: 'user123'
      });
      
      setResult(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error analyzing emotion:', error);
      alert('❌ Error analyzing facial emotion. Make sure backend is running.');
      setLoading(false);
    }
  };

  const getEmotionEmoji = (emotion) => {
    const emojiMap = {
      'happy': '😊',
      'sad': '😢',
      'angry': '😠',
      'fear': '😰',
      'surprise': '😲',
      'neutral': '😐',
      'disgust': '🤢'
    };
    return emojiMap[emotion] || '😐';
  };

  return (
    <div className="emotion-camera card">
      <h2>📸 Facial Emotion Analysis</h2>
      <p>Let us analyze your emotions through facial expressions</p>
      
      <div className="camera-container">
        {!cameraOn ? (
          <div className="camera-off">
            <div className="camera-icon">📷</div>
            <p>Camera is off</p>
            <button 
              className="btn-primary"
              onClick={() => setCameraOn(true)}
            >
              🎥 Turn On Camera
            </button>
          </div>
        ) : (
          <>
            <div className="webcam-wrapper">
              <Webcam
                audio={false}
                ref={webcamRef}
                screenshotFormat="image/jpeg"
                videoConstraints={videoConstraints}
                className="webcam-video"
              />
              <div className="face-overlay">
                <div className="face-guide"></div>
              </div>
            </div>
            
            <div className="camera-controls">
              <button 
                className="btn-capture"
                onClick={capturePhoto}
                disabled={loading}
              >
                {loading ? '🔄 Analyzing...' : '📸 Capture & Analyze'}
              </button>
              <button 
                className="btn-secondary"
                onClick={() => setCameraOn(false)}
              >
                ⏹️ Turn Off Camera
              </button>
            </div>
          </>
        )}
      </div>

      {result && (
        <div className="emotion-results">
          <div className="dominant-emotion">
            <div className="emotion-emoji-large">
              {getEmotionEmoji(result.dominant_emotion)}
            </div>
            <h3>Detected Emotion: {result.dominant_emotion}</h3>
            <p className="confidence">Confidence: {result.confidence.toFixed(1)}%</p>
          </div>

          <div className="wellness-score">
            <h4>Mental Wellness Score</h4>
            <div className="score-circle">
              <svg viewBox="0 0 100 100">
                <circle
                  cx="50"
                  cy="50"
                  r="45"
                  fill="none"
                  stroke="#e0e0e0"
                  strokeWidth="10"
                />
                <circle
                  cx="50"
                  cy="50"
                  r="45"
                  fill="none"
                  stroke="#667eea"
                  strokeWidth="10"
                  strokeDasharray={`${result.wellness_score * 2.827} 282.7`}
                  strokeLinecap="round"
                  transform="rotate(-90 50 50)"
                />
                <text
                  x="50"
                  y="55"
                  textAnchor="middle"
                  fontSize="20"
                  fontWeight="bold"
                  fill="#2c3e50"
                >
                  {result.wellness_score.toFixed(0)}
                </text>
              </svg>
            </div>
            <p>Score: {result.wellness_score.toFixed(0)}/100</p>
          </div>

          <div className={`risk-indicator ${result.risk_level.toLowerCase().replace(' ', '-')}`}>
            {result.risk_level === 'Low Risk' && '✅'}
            {result.risk_level === 'Moderate Risk' && '⚠️'}
            {result.risk_level === 'Higher Risk' && '🚨'}
            {' '}
            {result.risk_level}
          </div>

          <div className="all-emotions">
            <h4>All Detected Emotions:</h4>
            <div className="emotion-bars">
              {Object.entries(result.all_emotions).map(([emotion, percentage]) => (
                <div key={emotion} className="emotion-bar-item">
                  <span className="emotion-name">
                    {getEmotionEmoji(emotion)} {emotion}
                  </span>
                  <div className="bar-container">
                    <div 
                      className="bar-fill"
                      style={{width: `${percentage}%`}}
                    ></div>
                  </div>
                  <span className="emotion-percentage">{percentage.toFixed(1)}%</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default EmotionCamera;