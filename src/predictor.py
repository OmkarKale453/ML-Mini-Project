"""
Author Prediction Module
"""

import joblib
import numpy as np
from src.preprocessing import TextPreprocessor
from src.feature_extraction import FeatureExtractor


class AuthorPredictor:
    """
    Predict author of a given text
    """
    
    def __init__(self, model_path, feature_extractor=None, preprocessor=None):
        """
        Initialize predictor
        
        Args:
            model_path (str): Path to saved model
            feature_extractor (FeatureExtractor): Feature extractor instance
            preprocessor (TextPreprocessor): Preprocessor instance
        """
        self.model_data = joblib.load(model_path)
        self.model = self.model_data['model']
        self.class_names = self.model_data['class_names']
        self.feature_extractor = feature_extractor
        self.preprocessor = preprocessor if preprocessor else TextPreprocessor()
        
        print(f"Predictor loaded. Available authors: {self.class_names}")
    
    def predict_author(self, text, return_probabilities=False):
        """
        Predict the author of a given text
        
        Args:
            text (str): Input text
            return_probabilities (bool): Whether to return probabilities
            
        Returns:
            str or tuple: Predicted author (and probabilities if requested)
        """
        if self.feature_extractor is None:
            raise ValueError("Feature extractor not provided")
        
        # Preprocess text
        processed_text = ' '.join(self.preprocessor.preprocess(text))
        
        # Extract features (using transform, not fit_transform)
        tfidf_features = self.feature_extractor.transform_tfidf([processed_text])
        
        # Extract stylometric features
        stylometric_features = self.feature_extractor.extract_stylometric_features(text)
        stylometric_array = np.array([list(stylometric_features.values())])
        
        # Combine features
        features = np.hstack([tfidf_features, stylometric_array])
        
        # Handle negative values for Naive Bayes
        model_type = self.model_data.get('model_type', '')
        if model_type == 'naive_bayes' and np.any(features < 0):
            features = features - features.min() + 1e-10
        
        # Make prediction
        prediction = self.model.predict(features)[0]
        predicted_author = self.class_names[prediction]
        
        if return_probabilities:
            probabilities = self.model.predict_proba(features)[0]
            prob_dict = {author: prob for author, prob in zip(self.class_names, probabilities)}
            return predicted_author, prob_dict
        
        return predicted_author
    
    def predict_batch(self, texts):
        """
        Predict authors for multiple texts
        
        Args:
            texts (list): List of texts
            
        Returns:
            list: List of predicted authors
        """
        if self.feature_extractor is None:
            raise ValueError("Feature extractor not provided")
        
        # Preprocess all texts
        processed_texts = []
        for text in texts:
            processed_text = ' '.join(self.preprocessor.preprocess(text))
            processed_texts.append(processed_text)
        
        # Extract TF-IDF features
        tfidf_features = self.feature_extractor.transform_tfidf(processed_texts)
        
        # Extract stylometric features
        stylometric_features = []
        for text in texts:
            features = self.feature_extractor.extract_stylometric_features(text)
            stylometric_features.append(list(features.values()))
        
        # Combine features
        features = np.hstack([tfidf_features, np.array(stylometric_features)])
        
        # Handle negative values for Naive Bayes
        model_type = self.model_data.get('model_type', '')
        if model_type == 'naive_bayes' and np.any(features < 0):
            features = features - features.min() + 1e-10
        
        # Make predictions
        predictions = self.model.predict(features)
        predicted_authors = [self.class_names[pred] for pred in predictions]
        
        return predicted_authors
    
    def analyze_text(self, text):
        """
        Analyze text and provide detailed author prediction with confidence
        
        Args:
            text (str): Input text
            
        Returns:
            dict: Analysis results
        """
        predicted_author, probabilities = self.predict_author(text, return_probabilities=True)
        
        # Get stylometric features
        if self.feature_extractor:
            style_features = self.feature_extractor.extract_stylometric_features(text)
        else:
            style_features = {}
        
        # Get metadata
        metadata = self.preprocessor.preprocess_with_metadata(text)
        
        analysis = {
            'predicted_author': predicted_author,
            'confidence': max(probabilities.values()),
            'all_probabilities': probabilities,
            'text_statistics': {
                'num_words': metadata['num_words'],
                'num_sentences': metadata['num_sentences'],
                'avg_sentence_length': metadata['avg_sentence_length'],
                'lexical_diversity': metadata['lexical_diversity']
            },
            'stylometric_features': style_features
        }
        
        return analysis
    
    def print_prediction(self, text):
        """
        Print formatted prediction results
        
        Args:
            text (str): Input text
        """
        analysis = self.analyze_text(text)
        
        print("\n" + "="*70)
        print("AUTHOR IDENTIFICATION ANALYSIS")
        print("="*70)
        print(f"\nPredicted Author: {analysis['predicted_author']}")
        print(f"Confidence: {analysis['confidence']:.2%}")
        
        print("\nProbabilities for all authors:")
        for author, prob in sorted(analysis['all_probabilities'].items(), 
                                   key=lambda x: x[1], reverse=True):
            bar = "#" * int(prob * 50)
            print(f"  {author:<15} {prob:>6.2%} {bar}")
        
        print("\nText Statistics:")
        for key, value in analysis['text_statistics'].items():
            print(f"  {key}: {value:.2f}" if isinstance(value, float) else f"  {key}: {value}")
        
        print("="*70 + "\n")


if __name__ == "__main__":
    # Example usage (requires trained model)
    print("Predictor module loaded.")
    print("To use, first train a model using main.py")
    print("\nExample usage:")
    print("  from predictor import AuthorPredictor")
    print("  predictor = AuthorPredictor('models/model.pkl', feature_extractor, preprocessor)")
    print("  author = predictor.predict_author('Your text here...')")
