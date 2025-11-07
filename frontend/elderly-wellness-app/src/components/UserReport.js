import React, { useState } from 'react';
import axios from 'axios';
import './UserReport.css';

function UserReport() {
  const [userId, setUserId] = useState('');
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const generateReport = async () => {
    if (!userId.trim()) {
      setError('Please enter a User ID');
      return;
    }

    setLoading(true);
    setError('');
    
    try {
      const response = await axios.get(`http://localhost:8000/report/${userId}`);
      setReport(response.data);
    } catch (err) {
      setError('Failed to generate report. Make sure the user ID exists.');
      console.error('Report error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="user-report">
      <h2>📊 User Report Generator</h2>
      
      <div className="report-input">
        <input
          type="text"
          placeholder="Enter User ID"
          value={userId}
          onChange={(e) => setUserId(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && generateReport()}
        />
        <button onClick={generateReport} disabled={loading}>
          {loading ? 'Generating...' : 'Generate Report'}
        </button>
      </div>

      {error && <div className="error-message">{error}</div>}

      {report && (
        <div className="report-content">
          <div className="report-header">
            <h3>Report for User: {report.user_id}</h3>
            <p>Generated: {new Date(report.generated_at).toLocaleString()}</p>
          </div>

          <div className="report-stats">
            <div className="stat-card">
              <h4>Total Analyses</h4>
              <div className="stat-number">{report.statistics.total_analyses}</div>
            </div>
            <div className="stat-card">
              <h4>Avg Confidence</h4>
              <div className="stat-number">{report.statistics.average_confidence}%</div>
            </div>
            <div className="stat-card">
              <h4>Mood Entries</h4>
              <div className="stat-number">{report.statistics.total_mood_entries}</div>
            </div>
            <div className="stat-card">
              <h4>Avg Mood</h4>
              <div className="stat-number">{report.statistics.average_mood}/10</div>
            </div>
          </div>

          <div className="report-sections">
            <div className="report-section">
              <h4>Risk Distribution</h4>
              <div className="risk-distribution">
                {Object.entries(report.statistics.risk_distribution).map(([risk, count]) => (
                  <div key={risk} className={`risk-item ${risk.toLowerCase().replace(' ', '-')}`}>
                    <span className="risk-label">{risk}</span>
                    <span className="risk-count">{count}</span>
                  </div>
                ))}
              </div>
            </div>

            <div className="report-section">
              <h4>Recent Analyses</h4>
              <div className="recent-analyses">
                {report.recent_analyses.map((analysis, index) => (
                  <div key={index} className="analysis-item">
                    <div className="analysis-header">
                      <span className={`risk-badge ${analysis.risk_level.toLowerCase().replace(' ', '-')}`}>
                        {analysis.risk_level}
                      </span>
                      <span className="confidence">{analysis.confidence}%</span>
                    </div>
                    <div className="analysis-text">{analysis.text_preview}</div>
                    <div className="analysis-time">{new Date(analysis.timestamp).toLocaleString()}</div>
                  </div>
                ))}
              </div>
            </div>

            <div className="report-section">
              <h4>Recent Moods</h4>
              <div className="recent-moods">
                {report.recent_moods.map((mood, index) => (
                  <div key={index} className="mood-item">
                    <div className="mood-score">
                      <span className="score-number">{mood.mood_score}/10</span>
                    </div>
                    <div className="mood-emotions">
                      {mood.emotions.map((emotion, i) => (
                        <span key={i} className="emotion-tag">{emotion}</span>
                      ))}
                    </div>
                    <div className="mood-date">{mood.date}</div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default UserReport;