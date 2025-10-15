"""
Text Preprocessing Module for Author Identification
"""

import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.stem import WordNetLemmatizer

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')


class TextPreprocessor:
    """
    Handles text preprocessing for author identification
    """
    
    def __init__(self, remove_stopwords=True, lowercase=True, lemmatize=True):
        self.remove_stopwords = remove_stopwords
        self.lowercase = lowercase
        self.lemmatize = lemmatize
        self.lemmatizer = WordNetLemmatizer() if lemmatize else None
        self.stop_words = set(stopwords.words('english')) if remove_stopwords else set()
    
    def clean_text(self, text):
        """
        Clean and normalize text
        
        Args:
            text (str): Raw text
            
        Returns:
            str: Cleaned text
        """
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def tokenize_text(self, text):
        """
        Tokenize text into words
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of tokens
        """
        tokens = word_tokenize(text)
        return tokens
    
    def tokenize_sentences(self, text):
        """
        Tokenize text into sentences
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of sentences
        """
        sentences = sent_tokenize(text)
        return sentences
    
    def preprocess(self, text):
        """
        Complete preprocessing pipeline
        
        Args:
            text (str): Raw text
            
        Returns:
            list: Preprocessed tokens
        """
        # Clean text
        text = self.clean_text(text)
        
        # Convert to lowercase
        if self.lowercase:
            text = text.lower()
        
        # Tokenize
        tokens = self.tokenize_text(text)
        
        # Remove punctuation
        tokens = [token for token in tokens if token not in string.punctuation]
        
        # Remove stopwords
        if self.remove_stopwords:
            tokens = [token for token in tokens if token.lower() not in self.stop_words]
        
        # Lemmatize
        if self.lemmatize:
            tokens = [self.lemmatizer.lemmatize(token) for token in tokens]
        
        # Remove empty tokens
        tokens = [token for token in tokens if token.strip()]
        
        return tokens
    
    def preprocess_with_metadata(self, text):
        """
        Preprocess text and extract metadata
        
        Args:
            text (str): Raw text
            
        Returns:
            dict: Dictionary containing tokens and metadata
        """
        cleaned_text = self.clean_text(text)
        sentences = self.tokenize_sentences(cleaned_text)
        tokens = self.preprocess(text)
        
        # Calculate metadata
        metadata = {
            'tokens': tokens,
            'num_sentences': len(sentences),
            'num_words': len(tokens),
            'avg_sentence_length': len(tokens) / len(sentences) if sentences else 0,
            'unique_words': len(set(tokens)),
            'lexical_diversity': len(set(tokens)) / len(tokens) if tokens else 0
        }
        
        return metadata


def load_and_preprocess_file(filepath, preprocessor=None):
    """
    Load and preprocess text from a file
    
    Args:
        filepath (str): Path to text file
        preprocessor (TextPreprocessor): Preprocessor instance
        
    Returns:
        list: Preprocessed tokens
    """
    if preprocessor is None:
        preprocessor = TextPreprocessor()
    
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()
    
    return preprocessor.preprocess(text)


if __name__ == "__main__":
    # Example usage
    sample_text = """
    Natural language processing (NLP) is a subfield of linguistics, computer science, 
    and artificial intelligence concerned with the interactions between computers and 
    human language. It is used to apply machine learning algorithms to text and speech.
    """
    
    preprocessor = TextPreprocessor()
    tokens = preprocessor.preprocess(sample_text)
    
    print("Original text:")
    print(sample_text)
    print("\nPreprocessed tokens:")
    print(tokens)
    
    metadata = preprocessor.preprocess_with_metadata(sample_text)
    print("\nMetadata:")
    for key, value in metadata.items():
        if key != 'tokens':
            print(f"{key}: {value}")
