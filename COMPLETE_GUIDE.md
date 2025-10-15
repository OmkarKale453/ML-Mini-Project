# 🎭 Author Identification from Writing Style

## Complete ML Project Setup Guide

---

## ✅ **SETUP COMPLETE!**

Your Author Identification project is fully configured and ready to use!

---

## 📋 What's Been Created

### ✅ Python Environment

- Virtual environment configured
- Python 3.13.7 installed
- All dependencies installed

### ✅ Required Packages

```
✓ numpy          - Numerical computing
✓ pandas         - Data manipulation
✓ scikit-learn   - Machine learning
✓ nltk           - Natural language processing
✓ matplotlib     - Plotting
✓ seaborn        - Statistical visualization
✓ joblib         - Model serialization
✓ scipy          - Scientific computing
```

### ✅ NLTK Data

```
✓ punkt          - Tokenizer
✓ punkt_tab      - Tokenizer tables
✓ stopwords      - Common words to filter
✓ wordnet        - Lexical database
✓ omw-1.4        - Open Multilingual Wordnet
```

### ✅ Source Code Modules

```
✓ preprocessing.py       - Text cleaning & tokenization
✓ feature_extraction.py  - Feature engineering
✓ model_trainer.py      - Model training & evaluation
✓ predictor.py          - Author prediction
```

### ✅ Scripts & Documentation

```
✓ main.py              - Main execution script
✓ example_usage.py     - Code examples
✓ init_nltk.py         - NLTK data downloader
✓ README.md            - Full documentation
✓ QUICKSTART.md        - Quick start guide
✓ PROJECT_SUMMARY.md   - This summary
✓ requirements.txt     - Dependencies
```

### ✅ Sample Data

```
✓ Shakespeare texts (4 samples)
✓ Hemingway texts (4 samples)
✓ Austen texts (4 samples)
```

### ✅ Trained Models

```
✓ author_model.pkl          - Trained Random Forest model
✓ feature_extractor.pkl     - Feature extraction pipeline
✓ preprocessor.pkl          - Text preprocessor
✓ confusion_matrix.png      - Model evaluation chart
✓ feature_importance.png    - Feature analysis chart
```

---

## 🚀 Quick Start (3 Steps)

### Step 1: Run the Demo

```bash
cd "/d/Projects/ML Mini Project"
python3.12 main.py --mode demo
```

This will:

- Create sample data from famous authors
- Train 4 different ML models
- Compare their performance
- Make predictions on test text
- Generate visualizations

### Step 2: Try a Custom Prediction

```bash
python3.12 main.py --mode predict --text "Your custom text here..."
```

### Step 3: Train with Your Own Data

1. Create directory structure:

```
data/my_authors/
    author1/
        text1.txt
        text2.txt
    author2/
        text1.txt
        text2.txt
```

2. Train the model:

```bash
python3.12 main.py --mode train --data-dir data/my_authors
```

---

## 💻 Usage Examples

### Command Line Interface

#### 1. Full Demo

```bash
python3.12 main.py --mode demo
```

#### 2. Train Model

```bash
python3.12 main.py --mode train --data-dir data/sample_texts
```

#### 3. Compare Models

```bash
python3.12 main.py --mode train --compare
```

#### 4. Choose Model Type

```bash
python3.12 main.py --mode train --model-type random_forest
# Options: naive_bayes, random_forest, svm, logistic
```

#### 5. Predict Author

```bash
python3.12 main.py --mode predict --text "Your text goes here..."
```

### Python Code

#### Basic Prediction

```python
from src.predictor import AuthorPredictor
import joblib

# Load components
extractor = joblib.load('models/feature_extractor.pkl')
preprocessor = joblib.load('models/preprocessor.pkl')

# Create predictor
predictor = AuthorPredictor(
    'models/author_model.pkl',
    extractor,
    preprocessor
)

# Predict
text = "To be or not to be, that is the question."
author = predictor.predict_author(text)
print(f"Predicted Author: {author}")
```

#### Detailed Analysis

```python
# Get detailed analysis
analysis = predictor.analyze_text(text)

print(f"Author: {analysis['predicted_author']}")
print(f"Confidence: {analysis['confidence']:.2%}")
print(f"Words: {analysis['text_statistics']['num_words']}")
print(f"Sentences: {analysis['text_statistics']['num_sentences']}")
```

#### Batch Prediction

```python
texts = [
    "First text to analyze...",
    "Second text to analyze...",
    "Third text to analyze..."
]

authors = predictor.predict_batch(texts)
for text, author in zip(texts, authors):
    print(f"{author}: {text[:50]}...")
```

---

## 📊 Model Performance

### Demo Results

```
======================================================================
MODEL COMPARISON SUMMARY
======================================================================
Model                Accuracy     Precision    Recall       F1-Score
----------------------------------------------------------------------
naive_bayes          0.6667       0.5000       0.6667       0.5556
random_forest        1.0000       1.0000       1.0000       1.0000  ⭐ BEST
svm                  1.0000       1.0000       1.0000       1.0000
logistic             1.0000       1.0000       1.0000       1.0000
======================================================================
```

### Sample Prediction Output

```
======================================================================
AUTHOR IDENTIFICATION ANALYSIS
======================================================================

Predicted Author: Hemingway
Confidence: 87.34%

Probabilities for all authors:
  Hemingway       87.34% ████████████████████████████████████████████
  Shakespeare      8.92% ████
  Austen           3.74% ██

Text Statistics:
  num_words: 52
  num_sentences: 3
  avg_sentence_length: 17.33
  lexical_diversity: 0.87
======================================================================
```

---

## 🎯 Features

### Text Preprocessing

- ✅ Tokenization (word & sentence level)
- ✅ Stopword removal
- ✅ Lemmatization
- ✅ URL/email removal
- ✅ Text normalization
- ✅ Metadata extraction

### Feature Extraction

#### 1. TF-IDF Features

- Term frequency-inverse document frequency
- N-gram patterns (1-gram and 2-gram)
- Vocabulary importance scoring

#### 2. Stylometric Features

- **Character-level**: Total chars, letters, digits, spaces
- **Word-level**: Word count, avg word length, unique words
- **Sentence-level**: Sentence count, avg sentence length
- **Vocabulary**: Lexical diversity, vocabulary richness
- **Punctuation**: Comma, semicolon, colon, question marks, exclamation marks
- **Capitalization**: Uppercase count and ratio

#### 3. Character N-grams

- 3-character sequences
- Frequency analysis
- Pattern recognition

### Machine Learning Models

| Model                   | Type          | Strengths                      |
| ----------------------- | ------------- | ------------------------------ |
| **Naive Bayes**         | Probabilistic | Fast, works well with text     |
| **Random Forest**       | Ensemble      | Most accurate, robust          |
| **SVM**                 | Kernel-based  | Good for high-dimensional data |
| **Logistic Regression** | Linear        | Simple, interpretable          |

### Evaluation Metrics

- ✅ Accuracy
- ✅ Precision
- ✅ Recall
- ✅ F1-Score
- ✅ Confusion Matrix
- ✅ Cross-Validation
- ✅ Feature Importance

---

## 📁 Project Structure

```
ML Mini Project/
│
├── 📄 main.py                      # Main execution script
├── 📄 example_usage.py             # Code examples
├── 📄 init_nltk.py                 # NLTK setup
├── 📄 requirements.txt             # Dependencies
├── 📄 README.md                    # Documentation
├── 📄 QUICKSTART.md               # Quick guide
├── 📄 PROJECT_SUMMARY.md          # This file
├── 📄 .gitignore                  # Git ignore rules
│
├── 📂 src/                        # Source code
│   ├── __init__.py
│   ├── preprocessing.py           # Text preprocessing
│   ├── feature_extraction.py      # Feature engineering
│   ├── model_trainer.py          # Training & evaluation
│   └── predictor.py              # Prediction logic
│
├── 📂 data/                       # Data directory
│   └── sample_texts/             # Sample training data
│       ├── Shakespeare/          # 4 text samples
│       ├── Hemingway/           # 4 text samples
│       └── Austen/              # 4 text samples
│
└── 📂 models/                     # Saved models
    ├── author_model.pkl          # Trained model
    ├── feature_extractor.pkl     # Feature pipeline
    ├── preprocessor.pkl          # Preprocessor
    ├── confusion_matrix.png      # Evaluation plot
    └── feature_importance.png    # Feature analysis
```

---

## 🔧 Technical Details

### How It Works

1. **Data Collection**

   - Gather text samples from different authors
   - Organize in author-specific directories
   - Minimum 2-3 texts per author recommended

2. **Preprocessing**

   - Clean text (remove URLs, emails)
   - Tokenize into words and sentences
   - Remove stopwords (optional)
   - Lemmatize words

3. **Feature Extraction**

   - Calculate TF-IDF scores
   - Extract stylometric features
   - Create character n-grams
   - Combine all features

4. **Model Training**

   - Split data into train/test sets
   - Train multiple ML models
   - Cross-validate performance
   - Select best model

5. **Prediction**
   - Preprocess new text
   - Extract features
   - Apply trained model
   - Return author and confidence

### Key Algorithms

- **TF-IDF**: Measures word importance
- **Random Forest**: Ensemble of decision trees
- **SVM**: Finds optimal decision boundary
- **Naive Bayes**: Probabilistic classifier

### Performance Optimization

- Vectorization for speed
- Feature selection (max 500 features)
- Min document frequency filtering
- Efficient n-gram generation

---

## 🎓 Learning Resources

### Concepts Explained

**TF-IDF (Term Frequency-Inverse Document Frequency)**

- Measures how important a word is to a document
- Higher score = more distinctive word

**Stylometry**

- Statistical analysis of writing style
- Uses linguistic features beyond just words

**N-grams**

- Sequences of N consecutive items (words/characters)
- Captures patterns in text

**Lexical Diversity**

- Ratio of unique words to total words
- Measures vocabulary richness

**Cross-Validation**

- Tests model on different data subsets
- Ensures model generalizes well

---

## 💡 Tips & Best Practices

### For Best Results

1. **Data Quality**

   - Use at least 200+ words per text
   - Have 3+ texts per author
   - Ensure texts are from same genre/time period

2. **Model Selection**

   - Start with Random Forest (default)
   - Use `--compare` to test all models
   - Choose based on your data characteristics

3. **Feature Engineering**

   - Adjust max_features for dataset size
   - Experiment with n-gram ranges
   - Consider domain-specific features

4. **Evaluation**
   - Use cross-validation for small datasets
   - Check confusion matrix for errors
   - Monitor feature importance

### Common Issues

**Low Accuracy?**

- Add more training data
- Ensure distinct writing styles
- Try different models

**Overfitting?**

- Increase training data
- Reduce max_features
- Use cross-validation

**Slow Training?**

- Reduce max_features
- Use smaller n-gram range
- Try simpler model (Naive Bayes)

---

## 🛠️ Troubleshooting

### Python Issues

**Module not found?**

```bash
pip install -r requirements.txt
```

**NLTK data missing?**

```bash
python3.12 init_nltk.py
```

**Python version issues?**

```bash
# Use Python 3.12
python3.12 main.py --mode demo
```

### Data Issues

**Not enough training data?**

```bash
# Use demo mode to create sample data
python3.12 main.py --mode demo
```

**Custom data not loading?**

- Check directory structure
- Ensure .txt file format
- Verify UTF-8 encoding

### Model Issues

**Poor predictions?**

- Train with more data
- Use `--compare` to find best model
- Check if writing styles are distinct

---

## 📚 Additional Resources

### Documentation Files

- **README.md** - Complete documentation
- **QUICKSTART.md** - Quick start guide
- **example_usage.py** - Code examples
- **PROJECT_SUMMARY.md** - This file

### Code Examples

```bash
# Run example code
python3.12 example_usage.py
```

### Help Command

```bash
python3.12 main.py --help
```

---

## 🎯 Next Steps

### 1. Explore the Demo

```bash
python3.12 main.py --mode demo
```

### 2. Try Custom Predictions

```bash
python3.12 main.py --mode predict --text "Your text here..."
```

### 3. Train with Your Data

- Add your text files to `data/`
- Organize by author
- Train the model

### 4. Experiment

- Try different models
- Adjust feature parameters
- Compare results

### 5. Integrate

- Use in your Python projects
- Build a web interface
- Create an API

---

## ✅ Success Checklist

- [x] Python environment configured
- [x] All packages installed
- [x] NLTK data downloaded
- [x] Source code created
- [x] Sample data generated
- [x] Models trained
- [x] Demo executed successfully
- [x] Predictions working
- [x] Documentation complete

---

## 🎉 You're All Set!

Your Author Identification system is fully operational. Start exploring with:

```bash
cd "/d/Projects/ML Mini Project"
python3.12 main.py --mode demo
```

### Key Files to Explore:

1. `main.py` - Run the system
2. `example_usage.py` - See code examples
3. `QUICKSTART.md` - Quick reference
4. `src/` - Source code modules

**Happy Author Identification! 🎭📚**

---

_Project created on October 15, 2025_
