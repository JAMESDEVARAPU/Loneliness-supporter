import React, { useState } from 'react';
import axios from 'axios';
import './MedicalReport.css';

function MedicalReport() {
  const [userId, setUserId] = useState('');
  const [days, setDays] = useState(30);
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
      const response = await axios.get(`http://localhost:8000/medical-report/${userId}?days=${days}`);
      setReport(response.data);
    } catch (err) {
      setError('Failed to generate medical report. Please check the user ID.');
      console.error('Medical report error:', err);
    } finally {
      setLoading(false);
    }
  };

  const getRiskColor = (level) => {
    switch(level) {
      case 'HIGH': return '#dc3545';
      case 'MODERATE': return '#ffc107';
      case 'MILD': return '#fd7e14';
      case 'LOW': return '#28a745';
      default: return '#6c757d';
    }
  };

  const getAlertColor = (level) => {
    switch(level) {
      case 'IMMEDIATE': return '#dc3545';
      case 'SOON': return '#ffc107';
      case 'ROUTINE': return '#28a745';
      default: return '#6c757d';
    }
  };

  return (
    <div className="medical-report">
      <div className="report-header">
        <h2>🏥 Medical Report Generator</h2>
        <p>Comprehensive depression and loneliness assessment for healthcare providers</p>
      </div>
      
      <div className="report-controls">
        <div className="control-group">
          <label>Patient ID:</label>
          <input
            type="text"
            placeholder="Enter Patient ID"
            value={userId}
            onChange={(e) => setUserId(e.target.value)}
          />
        </div>
        <div className="control-group">
          <label>Report Period:</label>
          <select value={days} onChange={(e) => setDays(e.target.value)}>
            <option value={7}>Last 7 days</option>
            <option value={14}>Last 14 days</option>
            <option value={30}>Last 30 days</option>
            <option value={60}>Last 60 days</option>
            <option value={90}>Last 90 days</option>
          </select>
        </div>
        <button onClick={generateReport} disabled={loading} className="generate-btn">
          {loading ? 'Generating...' : 'Generate Medical Report'}
        </button>
      </div>

      {error && <div className="error-message">{error}</div>}

      {report && (
        <div className="medical-report-content">
          {/* Patient Information */}
          <div className="report-section patient-info">
            <h3>📋 Patient Information</h3>
            <div className="info-grid">
              <div><strong>Patient ID:</strong> {report.report_metadata.patient_id}</div>
              <div><strong>Name:</strong> {report.report_metadata.patient_name}</div>
              <div><strong>Report Period:</strong> {report.report_metadata.report_period}</div>
              <div><strong>Data Points:</strong> {report.report_metadata.data_points}</div>
              <div><strong>Generated:</strong> {new Date(report.report_metadata.report_generated).toLocaleString()}</div>
            </div>
          </div>

          {/* Depression Assessment */}
          <div className="report-section depression-assessment">
            <h3>🧠 Depression Risk Assessment</h3>
            <div className="risk-summary">
              <div className="risk-level" style={{backgroundColor: getRiskColor(report.depression_assessment.risk_level)}}>
                <span className="risk-label">Risk Level: {report.depression_assessment.risk_level}</span>
                <span className="risk-score">Score: {report.depression_assessment.depression_risk_score}/10</span>
              </div>
              <div className="clinical-recommendation">
                <strong>Clinical Recommendation:</strong> {report.depression_assessment.clinical_recommendation}
              </div>
            </div>
            
            {report.depression_assessment.indicators && report.depression_assessment.indicators.length > 0 && (
              <div className="indicators">
                <h4>Clinical Indicators:</h4>
                <ul>
                  {report.depression_assessment.indicators.map((indicator, index) => (
                    <li key={index}>{indicator}</li>
                  ))}
                </ul>
              </div>
            )}

            {report.depression_assessment.dsm5_considerations && report.depression_assessment.dsm5_considerations.length > 0 && (
              <div className="dsm5-considerations">
                <h4>DSM-5 Considerations:</h4>
                <ul>
                  {report.depression_assessment.dsm5_considerations.map((consideration, index) => (
                    <li key={index}>{consideration}</li>
                  ))}
                </ul>
              </div>
            )}
          </div>

          {/* Loneliness Assessment */}
          <div className="report-section loneliness-assessment">
            <h3>💔 Loneliness Risk Assessment</h3>
            <div className="loneliness-summary">
              <div className="loneliness-stats">
                <div className="stat-item">
                  <span className="stat-label">Risk Score</span>
                  <span className="stat-value">{report.loneliness_assessment.loneliness_risk_score}</span>
                </div>
                <div className="stat-item">
                  <span className="stat-label">High Risk Episodes</span>
                  <span className="stat-value">{report.loneliness_assessment.high_risk_episodes}</span>
                </div>
                <div className="stat-item">
                  <span className="stat-label">Risk Percentage</span>
                  <span className="stat-value">{report.loneliness_assessment.risk_percentage}%</span>
                </div>
              </div>
              <div className="intervention-urgency" style={{backgroundColor: getAlertColor(report.loneliness_assessment.intervention_urgency)}}>
                Intervention Urgency: {report.loneliness_assessment.intervention_urgency}
              </div>
            </div>
          </div>

          {/* Mood Analysis */}
          {report.mood_analysis.status !== 'insufficient_data' && (
            <div className="report-section mood-analysis">
              <h3>😊 Mood Pattern Analysis</h3>
              <div className="mood-stats">
                <div className="stat-card">
                  <h4>Average Mood</h4>
                  <div className="stat-number">{report.mood_analysis.average_mood}/10</div>
                  <div className="stat-trend">Trend: {report.mood_analysis.mood_trend}</div>
                </div>
                <div className="stat-card">
                  <h4>Low Mood Days</h4>
                  <div className="stat-number">{report.mood_analysis.low_mood_frequency.days_below_4}</div>
                  <div className="stat-trend">{report.mood_analysis.low_mood_frequency.percentage_low}% of entries</div>
                </div>
                <div className="stat-card">
                  <h4>Mood Stability</h4>
                  <div className="stat-number">{report.mood_analysis.mood_stability.stability_level}</div>
                  <div className="stat-trend">SD: {report.mood_analysis.mood_stability.standard_deviation}</div>
                </div>
              </div>
              
              {report.mood_analysis.concerning_emotions && report.mood_analysis.concerning_emotions.length > 0 && (
                <div className="concerning-emotions">
                  <h4>⚠️ Concerning Emotions:</h4>
                  <div className="emotion-tags">
                    {report.mood_analysis.concerning_emotions.map((emotion, index) => (
                      <span key={index} className="emotion-tag concerning">{emotion}</span>
                    ))}
                  </div>
                </div>
              )}
            </div>
          )}

          {/* Clinical Recommendations */}
          <div className="report-section clinical-recommendations">
            <h3>💊 Clinical Recommendations</h3>
            
            {report.clinical_recommendations.immediate_actions.length > 0 && (
              <div className="recommendation-category immediate">
                <h4>🚨 Immediate Actions Required</h4>
                <ul>
                  {report.clinical_recommendations.immediate_actions.map((action, index) => (
                    <li key={index}>{action}</li>
                  ))}
                </ul>
              </div>
            )}

            {report.clinical_recommendations.therapy_recommendations.length > 0 && (
              <div className="recommendation-category therapy">
                <h4>🗣️ Therapy Recommendations</h4>
                <ul>
                  {report.clinical_recommendations.therapy_recommendations.map((therapy, index) => (
                    <li key={index}>{therapy}</li>
                  ))}
                </ul>
              </div>
            )}

            {report.clinical_recommendations.medication_considerations.length > 0 && (
              <div className="recommendation-category medication">
                <h4>💊 Medication Considerations</h4>
                <ul>
                  {report.clinical_recommendations.medication_considerations.map((med, index) => (
                    <li key={index}>{med}</li>
                  ))}
                </ul>
              </div>
            )}

            {report.clinical_recommendations.lifestyle_interventions.length > 0 && (
              <div className="recommendation-category lifestyle">
                <h4>🏃 Lifestyle Interventions</h4>
                <ul>
                  {report.clinical_recommendations.lifestyle_interventions.map((intervention, index) => (
                    <li key={index}>{intervention}</li>
                  ))}
                </ul>
              </div>
            )}

            <div className="monitoring-frequency">
              <strong>Recommended Monitoring Frequency:</strong> {report.clinical_recommendations.monitoring_frequency}
            </div>
          </div>

          {/* Risk Analysis */}
          {report.risk_analysis.status !== 'insufficient_data' && (
            <div className="report-section risk-analysis">
              <h3>📊 Risk Pattern Analysis</h3>
              <div className="risk-distribution">
                <div className="risk-item low">
                  <span>Low Risk: {report.risk_analysis.risk_distribution.low_risk.count} ({report.risk_analysis.risk_distribution.low_risk.percentage}%)</span>
                </div>
                <div className="risk-item moderate">
                  <span>Moderate Risk: {report.risk_analysis.risk_distribution.moderate_risk.count} ({report.risk_analysis.risk_distribution.moderate_risk.percentage}%)</span>
                </div>
                <div className="risk-item high">
                  <span>High Risk: {report.risk_analysis.risk_distribution.high_risk.count} ({report.risk_analysis.risk_distribution.high_risk.percentage}%)</span>
                </div>
              </div>
              <div className="alert-level" style={{backgroundColor: getAlertColor(report.risk_analysis.alert_level)}}>
                Overall Alert Level: {report.risk_analysis.alert_level}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default MedicalReport;