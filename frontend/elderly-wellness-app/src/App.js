import React, { useState } from 'react';
import LandingPage from './components/LandingPage';
import Dashboard from './components/Dashboard';
import Auth from './components/Auth';
import './App.css';

function App() {
  const [showDashboard, setShowDashboard] = useState(false);
  const [user, setUser] = useState(null);
  const [showAuth, setShowAuth] = useState(false);

  const handleGetStarted = () => {
    setShowAuth(true);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleLogin = (userData) => {
    setUser(userData);
    setShowAuth(false);
    setShowDashboard(true);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleLogout = () => {
    setUser(null);
    setShowDashboard(false);
    setShowAuth(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleBackToHome = () => {
    setShowDashboard(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <div className="App">
      {showAuth ? (
        <Auth onLogin={handleLogin} />
      ) : !showDashboard ? (
        <LandingPage onGetStarted={handleGetStarted} />
      ) : (
        <>
          <div className="dashboard-header-bar">
            <button className="back-to-home" onClick={handleBackToHome}>
              ← Back to Home
            </button>
            <div className="user-info">
              Welcome, {user?.name || user?.email || user?.phone}!
              <button className="logout-button" onClick={handleLogout}>
                Logout
              </button>
            </div>
          </div>
          <Dashboard user={user} />
        </>
      )}
    </div>
  );
}

export default App;