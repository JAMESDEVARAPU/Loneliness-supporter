import React, { useState } from 'react';
import axios from 'axios';
import VoiceInput from './VoiceInput';
import StatsDashboard from './StatsDashboard';
import UserReport from './UserReport';
import MedicalReport from './MedicalReport';
import { translations, getTranslation } from '../utils/translations';
import './Dashboard.css';

function Dashboard({ user }) {
  const [text, setText] = useState('');
  const [language, setLanguage] = useState('english');
  const [result, setResult] = useState(null);
  const [mood, setMood] = useState(5);
  const [selectedEmotions, setSelectedEmotions] = useState([]);
  const [loading, setLoading] = useState(false);
  const [showStats, setShowStats] = useState(false);
  const [showReport, setShowReport] = useState(false);
  const [showMedicalReport, setShowMedicalReport] = useState(false);

  // Get translation helper
  const t = (key) => getTranslation(language, key);

  const emotions = ['happy', 'sad', 'angry', 'calm', 'content', 'excited', 'anxiety', 'stressed', 'peaceful'];

  const emotionEmojis = {
    happy: '😊',
    sad: '😢',
    angry: '😠',
    calm: '😌',
    content: '😌',
    excited: '🤩',
    anxiety: '😰',
    stressed: '😫',
    peaceful: '😇'
  };

  // Handle voice transcript
  const handleVoiceTranscript = (transcript) => {
    setText(prevText => prevText + ' ' + transcript);
  };

  const handleTextAnalysis = async () => {
    if (!text.trim()) {
      alert(t('enterText'));
      return;
    }

    setLoading(true);
    setResult(null);
    
    try {
      const response = await axios.post('http://localhost:8000/analyze/text', {
        user_id: user?.user_id || 'guest',
        text: text,
        language: language
      }, {
        headers: {
          'Content-Type': 'application/json'
        }
      });
      
      setTimeout(() => {
        setResult(response.data);
        setLoading(false);
      }, 100);
      
    } catch (error) {
      console.error('❌ Error:', error);
      setLoading(false);
      
      if (error.response) {
        alert(`❌ Server Error: ${error.response.status}`);
      } else if (error.request) {
        alert(t('backendError'));
      } else {
        alert(`❌ Error: ${error.message}`);
      }
    }
  };

  const handleEmotionToggle = (emotion) => {
    if (selectedEmotions.includes(emotion)) {
      setSelectedEmotions(selectedEmotions.filter(e => e !== emotion));
    } else {
      setSelectedEmotions([...selectedEmotions, emotion]);
    }
  };

  const handleMoodSubmit = async () => {
    try {
      const today = new Date().toISOString().split('T')[0];
      await axios.post('http://localhost:8000/mood/submit', {
        user_id: user?.user_id || 'guest',
        mood_score: parseInt(mood),
        emotions: selectedEmotions,
        date: today
      });
      alert(t('moodSaved'));
    } catch (error) {
      console.error('Error:', error);
      alert('❌ Error saving mood.');
    }
  };

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <h1>🌟 {t('title')}</h1>
        <p>{t('subtitle')}</p>
      </header>
      
      {/* Language Selector */}
      <div className="language-selector">
        <h3>{t('languageTitle')} / भाषा चुनें / భాష ఎంచుకోండి</h3>
        <div className="language-buttons">
          <button 
            className={language === 'english' ? 'active' : ''}
            onClick={() => setLanguage('english')}
          >
            English
          </button>
          <button 
            className={language === 'hindi' ? 'active' : ''}
            onClick={() => setLanguage('hindi')}
          >
            हिंदी (Hindi)
          </button>
          <button 
            className={language === 'telugu' ? 'active' : ''}
            onClick={() => setLanguage('telugu')}
          >
            తెలుగు (Telugu)
          </button>
        </div>
      </div>

      {/* Text Input with Voice */}
      <div className="text-input-section card">
        <h2>💭 {t('shareThoughts')}</h2>
        <p className="section-description">
          Share your feelings and thoughts. We'll analyze your emotional well-being and provide personalized recommendations.
        </p>
        
        {/* Voice Input Component */}
        <VoiceInput 
          onTranscript={handleVoiceTranscript} 
          language={language}
        />
        
        <div className="input-divider">
          <span>OR</span>
        </div>
        
        <textarea 
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder={t('textPlaceholder')}
          rows="6"
        />
        
        <div className="button-group">
          <button 
            className="clear-button" 
            onClick={() => setText('')}
            disabled={!text}
          >
            🗑️ Clear
          </button>
          <button 
            className="analyze-button"
            onClick={handleTextAnalysis} 
            disabled={loading || !text.trim()}
          >
            {loading ? `🔄 ${t('analyzingButton')}` : `🔍 ${t('analyzeButton')}`}
          </button>
        </div>
      </div>

      {/* Results */}
      {result && !loading && (
        <div className="results card">
          <h2>📊 {t('resultsTitle')}</h2>
          <div className={`risk-badge ${result.risk_level.toLowerCase().replace(' ', '-')}`}>
            {result.risk_level === 'Low Risk' && '✅'} 
            {result.risk_level === 'Moderate Risk' && '⚠️'} 
            {result.risk_level === 'Higher Risk' && '🚨'}
            {' '}
            {result.risk_level === 'Low Risk' && t('lowRisk')}
            {result.risk_level === 'Moderate Risk' && t('moderateRisk')}
            {result.risk_level === 'Higher Risk' && t('highRisk')}
          </div>
          <p className="confidence-score">
            <strong>{t('confidence')}:</strong> {result.confidence}%
          </p>
          
          {/* Model Agreement */}
          {result.model_agreement && (
            <p className="model-agreement">
              <strong>🤝 Model Agreement:</strong> {result.model_agreement}%
            </p>
          )}
          
          {result.probabilities && (
            <div className="probability-bars">
              <h3>{t('riskBreakdown')}:</h3>
              <div className="prob-item">
                <span className="prob-label">{t('lowRisk')}:</span>
                <div className="prob-bar">
                  <div 
                    className="prob-fill low" 
                    style={{width: `${result.probabilities.low_risk}%`}}
                  ></div>
                </div>
                <span className="prob-value">{result.probabilities.low_risk}%</span>
              </div>
              <div className="prob-item">
                <span className="prob-label">{t('moderateRisk')}:</span>
                <div className="prob-bar">
                  <div 
                    className="prob-fill moderate" 
                    style={{width: `${result.probabilities.moderate_risk}%`}}
                  ></div>
                </div>
                <span className="prob-value">{result.probabilities.moderate_risk}%</span>
              </div>
              <div className="prob-item">
                <span className="prob-label">{t('highRisk')}:</span>
                <div className="prob-bar">
                  <div 
                    className="prob-fill high" 
                    style={{width: `${result.probabilities.high_risk}%`}}
                  ></div>
                </div>
                <span className="prob-value">{result.probabilities.high_risk}%</span>
              </div>
            </div>
          )}

          {/* Analysis Method Info */}
          {result.analysis && (
            <div className="analysis-info">
              <p><strong>🤖 Analysis Method:</strong> {result.analysis.model_type}</p>
              <p><strong>📊 Features Used:</strong> {result.analysis.features_used.join(', ')}</p>
            </div>
          )}
          
          {result.recommendations && result.recommendations.length > 0 && (
            <div className="recommendations">
              <h3>💡 {t('recommendations')}:</h3>
              <ul>
                {result.recommendations.map((rec, index) => (
                  <li key={index}>{rec}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}

      {/* Mood Rating */}
      <div className="mood-rating card">
        <h2>😊 {t('moodTitle')}</h2>
        <p>{t('moodSubtitle')}</p>
        <input 
          type="range" 
          min="1" 
          max="10" 
          value={mood}
          onChange={(e) => setMood(e.target.value)}
          className="mood-slider"
        />
        <div className="mood-value">{mood} / 10</div>
        <div className="mood-emoji">
          {mood <= 3 && '😢'}
          {mood > 3 && mood <= 5 && '😐'}
          {mood > 5 && mood <= 7 && '🙂'}
          {mood > 7 && mood <= 9 && '😊'}
          {mood > 9 && '🤩'}
        </div>
      </div>

      {/* Emotion Selector */}
      <div className="emotion-selector card">
        <h2>💭 {t('emotionsTitle')}</h2>
        <p>{t('emotionsSubtitle')}</p>
        <div className="emotion-buttons">
          {emotions.map(emotion => (
            <button
              key={emotion}
              className={selectedEmotions.includes(emotion) ? 'selected' : ''}
              onClick={() => handleEmotionToggle(emotion)}
            >
              {emotionEmojis[emotion]} {t(emotion)}
            </button>
          ))}
        </div>
        <button className="submit-mood" onClick={handleMoodSubmit}>
          💾 {t('saveMoodButton')}
        </button>
      </div>

      {/* Navigation Buttons */}
      <div className="dashboard-navigation">
        <button 
          className="nav-btn"
          onClick={() => setShowStats(!showStats)}
        >
          {showStats ? '📉 Hide Statistics' : '📊 View Statistics'}
        </button>
        <button 
          className="nav-btn"
          onClick={() => setShowReport(!showReport)}
        >
          {showReport ? '📋 Hide Report' : '📊 User Report'}
        </button>
        <button 
          className="nav-btn"
          onClick={() => setShowMedicalReport(!showMedicalReport)}
        >
          {showMedicalReport ? '🏥 Hide Medical Report' : '🏥 Medical Report'}
        </button>
      </div>
      
      {/* Statistics Dashboard */}
      {showStats && <StatsDashboard />}
      
      {/* User Report */}
      {showReport && <UserReport />}
      
      {/* Medical Report */}
      {showMedicalReport && <MedicalReport />}
    </div>
  );
}

export default Dashboard;