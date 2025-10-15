# Author Identification from Writing Style

This project implements a machine learning system to identify authors based on their writing style using Natural Language Processing (NLP) techniques.

## Features

- **Text Preprocessing**: Tokenization, stopword removal, and lemmatization
- **Feature Extraction**: TF-IDF, N-grams, and stylometric features
- **Multiple Classifiers**: Naive Bayes, Random Forest, SVM, and Logistic Regression
- **Model Evaluation**: Accuracy, precision, recall, and F1-score
- **Visualization**: Confusion matrix and feature importance plots

## Project Structure

```
├── data/
│   ├── sample_texts/      # Sample text files for different authors
│   └── processed/         # Processed data files
├── models/                # Saved trained models
├── src/
│   ├── preprocessing.py   # Text preprocessing utilities
│   ├── feature_extraction.py  # Feature extraction methods
│   ├── model_trainer.py   # Model training and evaluation
│   └── predictor.py       # Author prediction
├── main.py                # Main execution script
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Installation

1. Create a virtual environment:

```bash
python -m venv .venv
source .venv/Scripts/activate  # On Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Download NLTK data:

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

## Usage

### Training a Model

```bash
python main.py --mode train --data-dir ./data/sample_texts
```

### Predicting Author

```bash
python main.py --mode predict --text "Your text here..."
```

### Evaluating Model

```bash
python main.py --mode evaluate
```

## Sample Data

The project includes sample texts from famous authors. You can add your own texts in the `data/sample_texts/` directory, organized in subdirectories by author name.

## Results

The model achieves high accuracy in identifying authors based on their unique writing styles, considering features like:

- Vocabulary richness
- Average sentence length
- Word frequency patterns
- N-gram patterns
- Punctuation usage

## License

MIT License
