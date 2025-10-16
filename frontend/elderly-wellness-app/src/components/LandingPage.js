import React from 'react';
import './LandingPage.css';

function LandingPage({ onGetStarted }) {
  return (
    <div className="landing-page">
      {/* Hero Section */}
      <div className="hero-section">
        <div className="hero-content">
          <div className="logo-container">
            <div className="logo-circle">
              <span className="logo-icon">🧠</span>
            </div>
          </div>
          
          <h1 className="hero-title">
            <span className="gradient-text">Mental Wellness</span>
            <br />
            Companion
          </h1>
          
          <p className="hero-subtitle">
            AI-Powered Support for Emotional Well-being
          </p>
          
          <p className="hero-description">
            Your personal mental health assistant that listens, understands, and provides 
            personalized support for elderly individuals. Available in English, Hindi, and Telugu.
          </p>
          
          <button className="cta-button" onClick={onGetStarted}>
            <span>Let's Start</span>
            <span className="arrow">→</span>
          </button>
        </div>
        
        <div className="hero-illustration">
          <div className="floating-card card-1">
            <span className="card-icon">😊</span>
            <span className="card-text">Track Mood</span>
          </div>
          <div className="floating-card card-2">
            <span className="card-icon">💬</span>
            <span className="card-text">Voice Input</span>
          </div>
          <div className="floating-card card-3">
            <span className="card-icon">📊</span>
            <span className="card-text">Progress</span>
          </div>
          <div className="floating-card card-4">
            <span className="card-icon">🎯</span>
            <span className="card-text">AI Analysis</span>
          </div>
        </div>
      </div>
      
      {/* Features Section */}
      <div className="features-section">
        <h2 className="section-title">How We Help You</h2>
        
        <div className="features-grid">
          <div className="feature-card">
            <div className="feature-icon">🎤</div>
            <h3>Voice & Text Input</h3>
            <p>Express yourself by speaking or typing in your preferred language</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">🤖</div>
            <h3>AI-Powered Analysis</h3>
            <p>Advanced machine learning detects loneliness risks and emotional patterns</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">💡</div>
            <h3>Personalized Support</h3>
            <p>Get customized recommendations based on your emotional state</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">📈</div>
            <h3>Progress Tracking</h3>
            <p>Visualize your mental wellness journey with beautiful charts</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">🌍</div>
            <h3>Multi-Language</h3>
            <p>Fully supported in English, हिंदी, and తెలుగు</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">🔒</div>
            <h3>Safe & Private</h3>
            <p>Your data is secure and completely confidential</p>
          </div>
        </div>
      </div>
      
      {/* How It Works Section */}
      <div className="how-it-works-section">
        <h2 className="section-title">Simple & Easy to Use</h2>
        
        <div className="steps-container">
          <div className="step">
            <div className="step-number">1</div>
            <div className="step-content">
              <h3>Share Your Feelings</h3>
              <p>Type or speak about how you're feeling today</p>
            </div>
          </div>
          
          <div className="step-arrow">→</div>
          
          <div className="step">
            <div className="step-number">2</div>
            <div className="step-content">
              <h3>AI Analysis</h3>
              <p>Our system analyzes your emotional state</p>
            </div>
          </div>
          
          <div className="step-arrow">→</div>
          
          <div className="step">
            <div className="step-number">3</div>
            <div className="step-content">
              <h3>Get Support</h3>
              <p>Receive personalized recommendations</p>
            </div>
          </div>
          
          <div className="step-arrow">→</div>
          
          <div className="step">
            <div className="step-number">4</div>
            <div className="step-content">
              <h3>Track Progress</h3>
              <p>Monitor your wellness journey over time</p>
            </div>
          </div>
        </div>
      </div>
      
      {/* Stats Section */}
      <div className="stats-section">
        <div className="stat-item">
          <div className="stat-number">24/7</div>
          <div className="stat-label">Always Available</div>
        </div>
        
        <div className="stat-item">
          <div className="stat-number">3</div>
          <div className="stat-label">Languages Supported</div>
        </div>
        
        <div className="stat-item">
          <div className="stat-number">100%</div>
          <div className="stat-label">Free & Open Source</div>
        </div>
        
        <div className="stat-item">
          <div className="stat-number">∞</div>
          <div className="stat-label">Unlimited Support</div>
        </div>
      </div>
      
      {/* CTA Section */}
      <div className="cta-section">
        <h2>Ready to Begin Your Wellness Journey?</h2>
        <p>Take the first step towards better mental health today</p>
        <button className="cta-button-large" onClick={onGetStarted}>
          <span>Start Now - It's Free</span>
          <span className="arrow">→</span>
        </button>
      </div>
      
      {/* Footer */}
      <footer className="landing-footer">
        <p>Built with ❤️ for elderly well-being</p>
        <p className="footer-note">
          🏥 Note: This is a supportive tool. For serious concerns, please consult a healthcare professional.
        </p>
      </footer>
    </div>
  );
}

export default LandingPage;
