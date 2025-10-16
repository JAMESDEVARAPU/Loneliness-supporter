from transformers import MarianMTModel, MarianTokenizer

class MultilingualTranslator:
    def __init__(self):
        self.models = {}
        self.tokenizers = {}
        
    def load_model(self, source_lang, target_lang):
        """Load translation model"""
        model_name = f'Helsinki-NLP/opus-mt-{source_lang}-{target_lang}'
        
        try:
            self.tokenizers[f'{source_lang}-{target_lang}'] = MarianTokenizer.from_pretrained(model_name)
            self.models[f'{source_lang}-{target_lang}'] = MarianMTModel.from_pretrained(model_name)
        except:
            print(f"Model for {source_lang}-{target_lang} not available")
    
    def translate(self, text, source_lang='en', target_lang='hi'):
        """Translate text"""
        model_key = f'{source_lang}-{target_lang}'
        
        if model_key not in self.models:
            self.load_model(source_lang, target_lang)
        
        inputs = self.tokenizers[model_key](text, return_tensors="pt", padding=True)
        translated = self.models[model_key].generate(**inputs)
        translated_text = self.tokenizers[model_key].decode(translated[0], skip_special_tokens=True)
        
        return translated_text