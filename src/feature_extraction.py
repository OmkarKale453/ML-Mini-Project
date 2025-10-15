"""
Feature Extraction Module for Author Identification
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from collections import Counter
import string


class FeatureExtractor:
    """
    Extract various features from text for author identification
    """
    
    def __init__(self, max_features=1000, ngram_range=(1, 2)):
        self.max_features = max_features
        self.ngram_range = ngram_range
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=max_features,
            ngram_range=ngram_range,
            min_df=2
        )
        self.count_vectorizer = CountVectorizer(
            max_features=max_features,
            ngram_range=ngram_range,
            min_df=2
        )
        self.fitted = False
    
    def fit_transform_tfidf(self, texts):
        """
        Fit TF-IDF vectorizer and transform texts
        
        Args:
            texts (list): List of text documents
            
        Returns:
            array: TF-IDF features
        """
        features = self.tfidf_vectorizer.fit_transform(texts)
        self.fitted = True
        return features.toarray()
    
    def transform_tfidf(self, texts):
        """
        Transform texts using fitted TF-IDF vectorizer
        
        Args:
            texts (list): List of text documents
            
        Returns:
            array: TF-IDF features
        """
        if not self.fitted:
            raise ValueError("Vectorizer not fitted. Call fit_transform_tfidf first.")
        
        features = self.tfidf_vectorizer.transform(texts)
        return features.toarray()
    
    def extract_stylometric_features(self, text):
        """
        Extract stylometric features from text
        
        Args:
            text (str): Input text
            
        Returns:
            dict: Dictionary of stylometric features
        """
        # Basic statistics
        words = text.split()
        sentences = text.split('.')
        
        # Character-level features
        char_count = len(text)
        letter_count = sum(c.isalpha() for c in text)
        digit_count = sum(c.isdigit() for c in text)
        space_count = sum(c.isspace() for c in text)
        
        # Word-level features
        word_count = len(words)
        avg_word_length = np.mean([len(word) for word in words]) if words else 0
        
        # Sentence-level features
        sentence_count = len([s for s in sentences if s.strip()])
        avg_sentence_length = word_count / sentence_count if sentence_count > 0 else 0
        
        # Vocabulary richness
        unique_words = len(set(words))
        lexical_diversity = unique_words / word_count if word_count > 0 else 0
        
        # Punctuation features
        punctuation_count = sum(c in string.punctuation for c in text)
        comma_count = text.count(',')
        semicolon_count = text.count(';')
        colon_count = text.count(':')
        question_mark_count = text.count('?')
        exclamation_mark_count = text.count('!')
        
        # Capitalization features
        uppercase_count = sum(c.isupper() for c in text)
        
        features = {
            'char_count': char_count,
            'letter_count': letter_count,
            'digit_count': digit_count,
            'space_count': space_count,
            'word_count': word_count,
            'avg_word_length': avg_word_length,
            'sentence_count': sentence_count,
            'avg_sentence_length': avg_sentence_length,
            'unique_words': unique_words,
            'lexical_diversity': lexical_diversity,
            'punctuation_count': punctuation_count,
            'comma_count': comma_count,
            'semicolon_count': semicolon_count,
            'colon_count': colon_count,
            'question_mark_count': question_mark_count,
            'exclamation_mark_count': exclamation_mark_count,
            'uppercase_count': uppercase_count,
            'punctuation_ratio': punctuation_count / char_count if char_count > 0 else 0,
            'uppercase_ratio': uppercase_count / letter_count if letter_count > 0 else 0
        }
        
        return features
    
    def extract_character_ngrams(self, text, n=3):
        """
        Extract character n-grams from text
        
        Args:
            text (str): Input text
            n (int): N-gram size
            
        Returns:
            Counter: Character n-gram frequencies
        """
        text = text.lower()
        ngrams = [text[i:i+n] for i in range(len(text)-n+1)]
        return Counter(ngrams)
    
    def extract_all_features(self, texts):
        """
        Extract all features from a list of texts
        
        Args:
            texts (list): List of text documents
            
        Returns:
            tuple: (tfidf_features, stylometric_features)
        """
        # TF-IDF features
        tfidf_features = self.fit_transform_tfidf(texts)
        
        # Stylometric features
        stylometric_features = []
        for text in texts:
            features = self.extract_stylometric_features(text)
            stylometric_features.append(list(features.values()))
        
        stylometric_features = np.array(stylometric_features)
        
        # Combine features
        combined_features = np.hstack([tfidf_features, stylometric_features])
        
        return combined_features
    
    def get_feature_names(self):
        """
        Get names of all features
        
        Returns:
            list: Feature names
        """
        tfidf_names = self.tfidf_vectorizer.get_feature_names_out().tolist()
        stylometric_names = [
            'char_count', 'letter_count', 'digit_count', 'space_count',
            'word_count', 'avg_word_length', 'sentence_count', 'avg_sentence_length',
            'unique_words', 'lexical_diversity', 'punctuation_count',
            'comma_count', 'semicolon_count', 'colon_count',
            'question_mark_count', 'exclamation_mark_count', 'uppercase_count',
            'punctuation_ratio', 'uppercase_ratio'
        ]
        return tfidf_names + stylometric_names


if __name__ == "__main__":
    # Example usage
    sample_texts = [
        "This is a sample text for author identification. It contains multiple sentences.",
        "Another sample text with different writing style. Notice the variations!",
        "A third example demonstrating feature extraction capabilities."
    ]
    
    extractor = FeatureExtractor(max_features=50)
    
    # Extract TF-IDF features
    tfidf_features = extractor.fit_transform_tfidf(sample_texts)
    print("TF-IDF features shape:", tfidf_features.shape)
    
    # Extract stylometric features
    for i, text in enumerate(sample_texts):
        features = extractor.extract_stylometric_features(text)
        print(f"\nStylometric features for text {i+1}:")
        for key, value in list(features.items())[:5]:
            print(f"  {key}: {value}")
    
    # Extract all features
    all_features = extractor.extract_all_features(sample_texts)
    print(f"\nCombined features shape: {all_features.shape}")
