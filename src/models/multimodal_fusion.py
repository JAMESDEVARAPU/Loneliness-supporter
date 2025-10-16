import numpy as np
from tensorflow import keras
from tensorflow.keras import layers

class MultiModalFusion:
    def __init__(self):
        self.model = None
        
    def build_model(self, text_input_dim, speech_input_dim):
        """Build multi-modal fusion model"""
        # Text input branch
        text_input = layers.Input(shape=(text_input_dim,), name='text_input')
        text_dense = layers.Dense(128, activation='relu')(text_input)
        text_dropout = layers.Dropout(0.3)(text_dense)
        
        # Speech input branch
        speech_input = layers.Input(shape=(speech_input_dim,), name='speech_input')
        speech_dense = layers.Dense(128, activation='relu')(speech_input)
        speech_dropout = layers.Dropout(0.3)(speech_dense)
        
        # Fusion layer
        merged = layers.concatenate([text_dropout, speech_dropout])
        fusion_dense = layers.Dense(64, activation='relu')(merged)
        fusion_dropout = layers.Dropout(0.3)(fusion_dense)
        
        # Output layer (3 classes: low, moderate, high risk)
        output = layers.Dense(3, activation='softmax', name='output')(fusion_dropout)
        
        self.model = keras.Model(
            inputs=[text_input, speech_input],
            outputs=output
        )
        
        self.model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return self.model
    
    def train(self, text_data, speech_data, labels, epochs=50):
        """Train the multimodal model"""
        history = self.model.fit(
            [text_data, speech_data],
            labels,
            epochs=epochs,
            batch_size=32,
            validation_split=0.2
        )
        
        return history
    