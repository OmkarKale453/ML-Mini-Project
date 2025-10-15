# Quick Start Guide - Author Identification

## 🚀 Getting Started

### 1. Run a Complete Demo

The easiest way to see the project in action:

```bash
python main.py --mode demo
```

This will:

- Create sample texts from Shakespeare, Hemingway, and Austen
- Train multiple models and compare them
- Make a sample prediction
- Generate visualizations (confusion matrix, feature importance)

### 2. Train Your Own Model

#### Option A: Use sample data

```bash
python main.py --mode train --data-dir data/sample_texts
```

#### Option B: Use your own data

1. Create a directory structure:

   ```
   my_data/
       author1/
           text1.txt
           text2.txt
       author2/
           text1.txt
           text2.txt
   ```

2. Train the model:
   ```bash
   python main.py --mode train --data-dir my_data
   ```

### 3. Compare Different Models

```bash
python main.py --mode train --compare
```

Available models:

- `naive_bayes` - Fast, works well with text data
- `random_forest` - Generally most accurate (default)
- `svm` - Good for high-dimensional data
- `logistic` - Simple and interpretable

### 4. Predict Author of a Text

```bash
python main.py --mode predict --text "Your text here. Make it a few sentences long for better accuracy."
```

### 5. Use in Python Code

```python
from src.preprocessing import TextPreprocessor
from src.feature_extraction import FeatureExtractor
from src.predictor import AuthorPredictor
import joblib

# Load saved components
extractor = joblib.load('models/feature_extractor.pkl')
preprocessor = joblib.load('models/preprocessor.pkl')

# Create predictor
predictor = AuthorPredictor('models/author_model.pkl', extractor, preprocessor)

# Predict author
text = "Your text here..."
author = predictor.predict_author(text)
print(f"Predicted author: {author}")

# Get detailed analysis
analysis = predictor.analyze_text(text)
print(f"Confidence: {analysis['confidence']:.2%}")
```

## 📊 Understanding the Results

### Model Metrics

- **Accuracy**: Overall correctness (higher is better)
- **Precision**: How many predicted authors are correct
- **Recall**: How many actual texts are correctly identified
- **F1-Score**: Balance between precision and recall

### Features Used

1. **TF-IDF Features**: Word importance scores
2. **Stylometric Features**:
   - Average word/sentence length
   - Vocabulary richness (lexical diversity)
   - Punctuation patterns
   - Character statistics

## 🎯 Tips for Best Results

1. **Data Requirements**:

   - At least 2-3 texts per author
   - Each text should be 200+ words
   - More data = better accuracy

2. **Writing Style Consistency**:

   - Works best with distinct writing styles
   - Fiction vs technical writing differ significantly
   - Time period and genre matter

3. **Model Selection**:
   - Start with Random Forest (default)
   - Use `--compare` to test all models
   - Choose based on accuracy for your data

## 📁 Project Files

- `main.py` - Main execution script
- `src/preprocessing.py` - Text cleaning and tokenization
- `src/feature_extraction.py` - Feature engineering
- `src/model_trainer.py` - Model training and evaluation
- `src/predictor.py` - Author prediction
- `init_nltk.py` - Download NLTK data
- `models/` - Saved trained models
- `data/sample_texts/` - Sample training data

## 🔧 Troubleshooting

**Import errors?**

```bash
pip install -r requirements.txt
```

**NLTK data missing?**

```bash
python init_nltk.py
```

**Need more sample data?**

```bash
python main.py --mode demo
```

## 📈 Example Output

```
AUTHOR IDENTIFICATION ANALYSIS
======================================================================
Predicted Author: Hemingway
Confidence: 87.34%

Probabilities for all authors:
  Hemingway       87.34% ████████████████████████████████████████████
  Shakespeare     8.92%  ████
  Austen          3.74%  ██

Text Statistics:
  num_words: 52
  num_sentences: 3
  avg_sentence_length: 17.33
  lexical_diversity: 0.87
======================================================================
```

Happy author identification! 🎭
