import React, { useState } from 'react';
import LandingPage from './components/LandingPage';
import Dashboard from './components/Dashboard';
import './App.css';

function App() {
  const [showDashboard, setShowDashboard] = useState(false);

  const handleGetStarted = () => {
    setShowDashboard(true);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleBackToHome = () => {
    setShowDashboard(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <div className="App">
      {!showDashboard ? (
        <LandingPage onGetStarted={handleGetStarted} />
      ) : (
        <>
          <button className="back-to-home" onClick={handleBackToHome}>
            ← Back to Home
          </button>
          <Dashboard />
        </>
      )}
    </div>
  );
}

export default App;