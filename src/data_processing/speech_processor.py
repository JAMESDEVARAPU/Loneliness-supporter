import librosa
import numpy as np
import soundfile as sf

class SpeechProcessor:
    def __init__(self, sample_rate=22050):
        self.sample_rate = sample_rate
    
    def load_audio(self, audio_path):
        """Load audio file"""
        audio, sr = librosa.load(audio_path, sr=self.sample_rate)
        return audio, sr
    
    def extract_features(self, audio_path):
        """Extract speech features for emotion/loneliness detection"""
        audio, sr = self.load_audio(audio_path)
        
        # Extract MFCC features
        mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
        mfcc_mean = np.mean(mfcc, axis=1)
        
        # Extract pitch
        pitches, magnitudes = librosa.piptrack(y=audio, sr=sr)
        pitch_mean = np.mean(pitches[pitches > 0])
        
        # Extract energy
        energy = np.sum(librosa.feature.rms(y=audio))
        
        return {
            'mfcc': mfcc_mean,
            'pitch': pitch_mean,
            'energy': energy
        }
    