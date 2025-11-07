import React, { useState } from 'react';
import axios from 'axios';
import './Auth.css';

function Auth({ onLogin }) {
  const [isLogin, setIsLogin] = useState(true);
  const [formData, setFormData] = useState({
    email: '',
    phone: '',
    password: '',
    name: ''
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleInputChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
    setError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      if (isLogin) {
        // Login
        const loginData = formData.email || formData.phone;
        if (!loginData) {
          setError('Please enter email or phone number');
          setLoading(false);
          return;
        }
        const response = await axios.post('http://localhost:8000/auth/login', {
          login: loginData,
          password: formData.password
        });
        
        if (response.data.success) {
          onLogin(response.data);
        }
      } else {
        // Register
        if (!formData.email && !formData.phone) {
          setError('Please provide either email or phone number');
          setLoading(false);
          return;
        }
        
        console.log('Sending registration data:', {
          email: formData.email || null,
          phone: formData.phone || null,
          password: '***',
          name: formData.name || null
        });
        
        const response = await axios.post('http://localhost:8000/auth/register', {
          email: formData.email || "",
          phone: formData.phone || "",
          password: formData.password,
          name: formData.name || ""
        });
        
        console.log('Registration response:', response.data);
        
        if (response.data.success) {
          onLogin(response.data);
        }
      }
    } catch (err) {
      console.error('Auth error:', err);
      let errorMessage = 'Authentication failed';
      
      if (err.response?.data?.detail) {
        errorMessage = typeof err.response.data.detail === 'string' ? err.response.data.detail : JSON.stringify(err.response.data.detail);
      } else if (err.response?.data?.message) {
        errorMessage = typeof err.response.data.message === 'string' ? err.response.data.message : JSON.stringify(err.response.data.message);
      } else if (err.message) {
        errorMessage = err.message;
      } else if (err.code === 'ERR_NETWORK') {
        errorMessage = 'Cannot connect to server. Make sure backend is running.';
      }
      
      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-container">
      <div className="auth-card">
        <div className="auth-header">
          <h2>{isLogin ? '🔐 Login' : '📝 Create Account'}</h2>
          <p>Mental Wellness Companion</p>
        </div>

        <form onSubmit={handleSubmit} className="auth-form">
          {!isLogin && (
            <div className="form-group">
              <label>Name (Optional)</label>
              <input
                type="text"
                name="name"
                value={formData.name}
                onChange={handleInputChange}
                placeholder="Your name"
              />
            </div>
          )}

          <div className="form-group">
            <label>Email {!isLogin && '(Optional if phone provided)'}</label>
            <input
              type="email"
              name="email"
              value={formData.email}
              onChange={handleInputChange}
              placeholder="your@email.com"
              required={isLogin && !formData.phone}
            />
          </div>

          {!isLogin && (
            <div className="form-group">
              <label>Phone Number (Optional if email provided)</label>
              <input
                type="tel"
                name="phone"
                value={formData.phone}
                onChange={handleInputChange}
                placeholder="+1234567890"
              />
            </div>
          )}

          <div className="form-group">
            <label>Password</label>
            <input
              type="password"
              name="password"
              value={formData.password}
              onChange={handleInputChange}
              placeholder="Password (min 6 characters)"
              required
              minLength="6"
            />
          </div>

          {error && <div className="error-message">{typeof error === 'string' ? error : JSON.stringify(error)}</div>}

          <button type="submit" disabled={loading} className="auth-button">
            {loading ? 'Please wait...' : (isLogin ? 'Login' : 'Create Account')}
          </button>
        </form>

        <div className="auth-switch">
          <p>
            {isLogin ? "Don't have an account? " : "Already have an account? "}
            <button 
              type="button" 
              onClick={() => setIsLogin(!isLogin)}
              className="switch-button"
            >
              {isLogin ? 'Sign Up' : 'Login'}
            </button>
          </p>
        </div>
      </div>
    </div>
  );
}

export default Auth;