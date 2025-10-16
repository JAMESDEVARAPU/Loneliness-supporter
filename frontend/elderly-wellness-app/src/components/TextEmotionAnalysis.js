import React, { useState } from 'react';
import axios from 'axios';
import './TextEmotionAnalysis.css';

function TextEmotionAnalysis() {
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyzeEmotion = async () => {
    if (!text.trim()) {
      alert('Please enter some text');
      return;
    }

    setLoading(true);
    try {
      const response = await axios.post('http://localhost:8000/analyze/emotion', {
        text: text,
        user_id: 'user123'
      });
      
      setResult(response.data);
    } catch (error) {
      console.error('Error:', error);
      alert('Error analyzing emotion. Make sure backend is running.');
    }
    setLoading(false);
  };

  const getEmotionEmoji = (emotion) => {
    const emojiMap = {
      'joy': '😊',
      'sadness': '😢',
      'anger': '😠',
      'fear': '😰',
      'surprise': '😲',
      'neutral': '😐',
      'love': '❤️',
      'loneliness': '😔',
      'disgust': '🤢'
    };
    return emojiMap[emotion] || '😐';
  };

  return (
    <div className="text-emotion-analysis card">
      <h2>💭 Advanced Emotion Analysis</h2>
      <p>Deep emotion detection from your text using AI</p>

      <textarea
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Describe your feelings in detail... The more you write, the better the analysis!"
        rows="5"
        className="emotion-textarea"
      />

      <button 
        className="analyze-emotion-btn"
        onClick={analyzeEmotion} 
        disabled={loading || !text.trim()}
      >
        {loading ? '🔄 Analyzing Emotions...' : '🔍 Analyze Emotions'}
      </button>

      {result && (
        <div className="emotion-results">
          <div className="dominant-emotion">
            <div className="emotion-emoji-large">
              {getEmotionEmoji(result.dominant_emotion)}
            </div>
            <h3>Detected: {result.dominant_emotion.toUpperCase()}</h3>
            <p className="confidence">Confidence: {result.confidence.toFixed(1)}%</p>
          </div>

          <div className="wellness-indicator">
            <h4>🎯 Mental Wellness Score</h4>
            <div className="wellness-bar-container">
              <div 
                className="wellness-bar-fill"
                style={{
                  width: `${result.wellness_score}%`,
                  background: result.wellness_score > 70 ? '#27ae60' : 
                             result.wellness_score > 40 ? '#f39c12' : '#e74c3c'
                }}
              >
                <span className="wellness-text">{result.wellness_score.toFixed(0)}%</span>
              </div>
            </div>
          </div>

          <div className={`risk-badge ${result.risk_level.toLowerCase().replace(' ', '-')}`}>
            {result.risk_level === 'Low Risk' && '✅'}
            {result.risk_level === 'Moderate Risk' && '⚠️'}
            {result.risk_level === 'Higher Risk' && '🚨'}
            {' '}
            {result.risk_level}
          </div>

          <div className="sentiment-info">
            <h4>📊 Sentiment Analysis</h4>
            <div className="sentiment-item">
              <span>Sentiment Score:</span>
              <span className={result.sentiment_score >= 0 ? 'positive' : 'negative'}>
                {result.sentiment_score >= 0 ? '👍' : '👎'} {result.sentiment_score.toFixed(2)}
              </span>
            </div>
            <div className="sentiment-meter">
              <div 
                className="sentiment-indicator"
                style={{left: `${(result.sentiment_score + 1) * 50}%`}}
              ></div>
            </div>
            <div className="sentiment-labels">
              <span>😢 Negative</span>
              <span>😐 Neutral</span>
              <span>😊 Positive</span>
            </div>
          </div>

          {result.emotion_scores && Object.keys(result.emotion_scores).length > 0 && (
            <div className="emotion-breakdown">
              <h4>🎭 Detailed Emotion Breakdown</h4>
              {Object.entries(result.emotion_scores)
                .filter(([emotion, score]) => score > 0)
                .sort((a, b) => b[1] - a[1])
                .map(([emotion, score]) => (
                  <div key={emotion} className="emotion-item">
                    <span className="emotion-label">
                      {getEmotionEmoji(emotion)} {emotion.charAt(0).toUpperCase() + emotion.slice(1)}
                    </span>
                    <div className="emotion-bar">
                      <div 
                        className="emotion-bar-fill"
                        style={{width: `${(score / 5) * 100}%`}}
                      ></div>
                    </div>
                    <span className="emotion-count">{score}</span>
                  </div>
                ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default TextEmotionAnalysis;