import React, { useState, useEffect, useRef } from 'react';
import './VoiceInput.css';

function VoiceInput({ onTranscript, language }) {
  const [isListening, setIsListening] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [isSupported, setIsSupported] = useState(true);
  const recognitionRef = useRef(null);

  useEffect(() => {
    // Check if browser supports speech recognition
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    
    if (!SpeechRecognition) {
      setIsSupported(false);
      console.warn('Speech recognition not supported in this browser');
      return;
    }

    // Create recognition instance only once
    if (!recognitionRef.current) {
      const recognitionInstance = new SpeechRecognition();
      recognitionInstance.continuous = true;
      recognitionInstance.interimResults = true;

      recognitionInstance.onstart = () => {
        console.log('🎤 Voice recognition started');
        setIsListening(true);
      };

      recognitionInstance.onresult = (event) => {
        let interimTranscript = '';
        let finalTranscript = '';

        for (let i = event.resultIndex; i < event.results.length; i++) {
          const transcriptPiece = event.results[i][0].transcript;
          if (event.results[i].isFinal) {
            finalTranscript += transcriptPiece + ' ';
          } else {
            interimTranscript += transcriptPiece;
          }
        }

        const fullTranscript = finalTranscript || interimTranscript;
        setTranscript(fullTranscript);
        
        if (finalTranscript) {
          onTranscript(finalTranscript.trim());
        }
      };

      recognitionInstance.onerror = (event) => {
        console.error('❌ Speech recognition error:', event.error);
        
        if (event.error === 'not-allowed') {
          alert('⚠️ Microphone access denied. Please allow microphone access in your browser settings.');
        } else if (event.error === 'no-speech') {
          console.log('No speech detected. Continuing to listen...');
        } else if (event.error === 'aborted') {
          console.log('Speech recognition aborted');
        }
        
        setIsListening(false);
      };

      recognitionInstance.onend = () => {
        console.log('🎤 Voice recognition ended');
        setIsListening(false);
      };

      recognitionRef.current = recognitionInstance;
    }

    // Update language when it changes
    const languageMap = {
      'english': 'en-US',
      'hindi': 'hi-IN',
      'telugu': 'te-IN'
    };
    
    if (recognitionRef.current) {
      recognitionRef.current.lang = languageMap[language] || 'en-US';
    }

    // Cleanup function
    return () => {
      if (recognitionRef.current && isListening) {
        try {
          recognitionRef.current.stop();
        } catch (error) {
          console.error('Error stopping recognition:', error);
        }
      }
    };
  }, [language]);

  const startListening = () => {
    if (recognitionRef.current && !isListening) {
      try {
        setTranscript('');
        recognitionRef.current.start();
      } catch (error) {
        console.error('Error starting recognition:', error);
        if (error.message.includes('already started')) {
          // If already started, just update state
          setIsListening(true);
        }
      }
    }
  };

  const stopListening = () => {
    if (recognitionRef.current && isListening) {
      try {
        recognitionRef.current.stop();
      } catch (error) {
        console.error('Error stopping recognition:', error);
      }
      setIsListening(false);
    }
  };

  const toggleListening = () => {
    if (isListening) {
      stopListening();
    } else {
      startListening();
    }
  };

  if (!isSupported) {
    return (
      <div className="voice-input-container">
        <div className="voice-not-supported">
          <p>⚠️ Voice input is not supported in this browser.</p>
          <p>Please use Chrome, Edge, or Safari for voice features.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="voice-input-container">
      <button 
        className={`voice-button ${isListening ? 'listening' : ''}`}
        onClick={toggleListening}
        title={isListening ? 'Click to stop recording' : 'Click to start voice input'}
      >
        {isListening ? (
          <>
            <span className="pulse-ring"></span>
            <span className="pulse-ring pulse-ring-delay"></span>
            <span className="mic-icon">🎙️</span>
            <span className="voice-text">Listening... (Click to Stop)</span>
          </>
        ) : (
          <>
            <span className="mic-icon">🎤</span>
            <span className="voice-text">Click to Speak</span>
          </>
        )}
      </button>
      
      {transcript && (
        <div className="live-transcript">
          <p className="transcript-label">📝 You said:</p>
          <p className="transcript-text">{transcript}</p>
        </div>
      )}
      
      {isListening && (
        <div className="listening-indicator">
          <div className="sound-wave">
            <span></span>
            <span></span>
            <span></span>
            <span></span>
            <span></span>
          </div>
          <p>Speak now in {language === 'english' ? 'English' : language === 'hindi' ? 'हिंदी' : 'తెలుగు'}...</p>
        </div>
      )}
    </div>
  );
}

export default VoiceInput;