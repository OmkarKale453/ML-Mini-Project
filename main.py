"""
Main Script for Author Identification System
"""

import os
import argparse
import numpy as np
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

from src.preprocessing import TextPreprocessor
from src.feature_extraction import FeatureExtractor
from src.model_trainer import AuthorIdentificationModel, compare_models
from src.predictor import AuthorPredictor


def load_data_from_directory(data_dir):
    """
    Load text data from directory structure
    
    Directory structure:
        data_dir/
            author1/
                text1.txt
                text2.txt
            author2/
                text1.txt
                text2.txt
    
    Args:
        data_dir (str): Path to data directory
        
    Returns:
        tuple: (texts, labels, author_names)
    """
    texts = []
    labels = []
    author_names = []
    
    if not os.path.exists(data_dir):
        print(f"Data directory not found: {data_dir}")
        return None, None, None
    
    # Get all author directories
    authors = [d for d in os.listdir(data_dir) 
               if os.path.isdir(os.path.join(data_dir, d))]
    
    if not authors:
        print(f"No author directories found in {data_dir}")
        return None, None, None
    
    author_names = sorted(authors)
    
    for author_idx, author in enumerate(author_names):
        author_dir = os.path.join(data_dir, author)
        text_files = [f for f in os.listdir(author_dir) if f.endswith('.txt')]
        
        for text_file in text_files:
            file_path = os.path.join(author_dir, text_file)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    text = f.read()
                    if text.strip():  # Only add non-empty texts
                        texts.append(text)
                        labels.append(author_idx)
            except Exception as e:
                print(f"Error reading {file_path}: {e}")
    
    print(f"\nLoaded {len(texts)} texts from {len(author_names)} authors:")
    for i, author in enumerate(author_names):
        count = sum(1 for label in labels if label == i)
        print(f"  - {author}: {count} texts")
    
    return texts, np.array(labels), author_names


def create_sample_data(data_dir):
    """
    Create sample text data for demonstration
    
    Args:
        data_dir (str): Directory to create sample data
    """
    os.makedirs(data_dir, exist_ok=True)
    
    # Sample texts in different writing styles
    sample_data = {
        'Shakespeare': [
            """To be, or not to be, that is the question: Whether 'tis nobler in the mind to suffer
            The slings and arrows of outrageous fortune, Or to take arms against a sea of troubles
            And by opposing end them. To die—to sleep, No more; and by a sleep to say we end
            The heart-ache and the thousand natural shocks That flesh is heir to: 'tis a consummation
            Devoutly to be wish'd.""",
            
            """All the world's a stage, And all the men and women merely players; They have their exits
            and their entrances, And one man in his time plays many parts, His acts being seven ages.
            At first, the infant, Mewling and puking in the nurse's arms. Then the whining schoolboy,
            with his satchel And shining morning face, creeping like snail Unwillingly to school.""",
            
            """Friends, Romans, countrymen, lend me your ears; I come to bury Caesar, not to praise him.
            The evil that men do lives after them; The good is oft interred with their bones; So let it be
            with Caesar. The noble Brutus Hath told you Caesar was ambitious: If it were so, it was a
            grievous fault, And grievously hath Caesar answer'd it.""",
            
            """But, soft! what light through yonder window breaks? It is the east, and Juliet is the sun.
            Arise, fair sun, and kill the envious moon, Who is already sick and pale with grief, That thou
            her maid art far more fair than she: Be not her maid, since she is envious."""
        ],
        
        'Hemingway': [
            """The old man was thin and gaunt with deep wrinkles in the back of his neck. The brown
            blotches of the benevolent skin cancer the sun brings from its reflection on the tropic sea
            were on his cheeks. The blotches ran well down the sides of his face and his hands had the
            deep-creased scars from handling heavy fish on the cords.""",
            
            """He was an old man who fished alone in a skiff in the Gulf Stream and he had gone
            eighty-four days now without taking a fish. In the first forty days a boy had been with him.
            But after forty days without a fish the boy's parents had told him that the old man was now
            definitely and finally salao, which is the worst form of unlucky.""",
            
            """In the late summer of that year we lived in a house in a village that looked across the river
            and the plain to the mountains. In the bed of the river there were pebbles and boulders, dry and
            white in the sun, and the water was clear and swiftly moving and blue in the channels.""",
            
            """It was a pleasant cafe, warm and clean and friendly, and I hung up my old water-proof on the
            coat rack to dry and put my worn and weathered felt hat on the rack above the bench. The waiter
            brought me a cafe creme and I took out a notebook from the pocket of the coat."""
        ],
        
        'Austen': [
            """It is a truth universally acknowledged, that a single man in possession of a good fortune,
            must be in want of a wife. However little known the feelings or views of such a man may be
            on his first entering a neighbourhood, this truth is so well fixed in the minds of the
            surrounding families, that he is considered the rightful property of some one or other of
            their daughters.""",
            
            """Emma Woodhouse, handsome, clever, and rich, with a comfortable home and happy disposition,
            seemed to unite some of the best blessings of existence; and had lived nearly twenty-one
            years in the world with very little to distress or vex her. She was the youngest of the two
            daughters of a most affectionate, indulgent father; and had, in consequence of her sister's
            marriage, been mistress of his house from a very early period.""",
            
            """There was no possibility of taking a walk that day. We had been wandering, indeed, in the
            leafless shrubbery an hour in the morning; but since dinner (Mrs. Reed, when there was no
            company, dined early) the cold winter wind had brought with it clouds so sombre, and a rain
            so penetrating, that further outdoor exercise was now out of the question.""",
            
            """Mr. Bennet was among the earliest of those who waited on Mr. Bingley. He had always intended
            to visit him, though to the last always assuring his wife that he should not go; and till the
            evening after the visit was paid she had no knowledge of it. It was then disclosed in the
            following manner."""
        ]
    }
    
    for author, texts in sample_data.items():
        author_dir = os.path.join(data_dir, author)
        os.makedirs(author_dir, exist_ok=True)
        
        for i, text in enumerate(texts):
            file_path = os.path.join(author_dir, f'text_{i+1}.txt')
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(text)
    
    print(f"Sample data created in {data_dir}")


def train_model(data_dir, model_type='random_forest', compare=False):
    """
    Train author identification model
    
    Args:
        data_dir (str): Path to data directory
        model_type (str): Type of model to train
        compare (bool): Whether to compare multiple models
    """
    print("\n" + "="*70)
    print("TRAINING AUTHOR IDENTIFICATION MODEL")
    print("="*70)
    
    # Load data
    print("\nLoading data...")
    texts, labels, author_names = load_data_from_directory(data_dir)
    
    if texts is None or len(texts) == 0:
        print("\nNo data found. Creating sample data...")
        create_sample_data(data_dir)
        texts, labels, author_names = load_data_from_directory(data_dir)
    
    if len(texts) < 2:
        print("Error: Need at least 2 texts to train a model")
        return
    
    # Split data
    X_train_text, X_test_text, y_train, y_test = train_test_split(
        texts, labels, test_size=0.2, random_state=42, stratify=labels
    )
    
    print(f"\nTraining set: {len(X_train_text)} texts")
    print(f"Test set: {len(X_test_text)} texts")
    
    # Preprocess and extract features
    print("\nPreprocessing and extracting features...")
    preprocessor = TextPreprocessor(remove_stopwords=False)
    extractor = FeatureExtractor(max_features=500, ngram_range=(1, 2))
    
    X_train = extractor.extract_all_features(X_train_text)
    X_test = extractor.transform_tfidf(X_test_text)
    
    # Add stylometric features to test set
    test_stylometric = []
    for text in X_test_text:
        features = extractor.extract_stylometric_features(text)
        test_stylometric.append(list(features.values()))
    X_test = np.hstack([X_test, np.array(test_stylometric)])
    
    print(f"Feature matrix shape: {X_train.shape}")
    
    # Train model(s)
    if compare:
        results = compare_models(X_train, X_test, y_train, y_test, author_names)
        # Save best model
        best_model_type = max(results.items(), key=lambda x: x[1]['accuracy'])[0]
        model_type = best_model_type
    
    # Train final model
    print(f"\nTraining final model: {model_type}")
    model = AuthorIdentificationModel(model_type=model_type)
    model.train(X_train, y_train, class_names=author_names)
    
    # Evaluate
    metrics = model.evaluate(X_test, y_test)
    
    # Save model and components
    os.makedirs('models', exist_ok=True)
    model_path = 'models/author_model.pkl'
    extractor_path = 'models/feature_extractor.pkl'
    preprocessor_path = 'models/preprocessor.pkl'
    
    model.save_model(model_path)
    
    import joblib
    joblib.dump(extractor, extractor_path)
    joblib.dump(preprocessor, preprocessor_path)
    
    print(f"\nModel saved to {model_path}")
    print(f"Feature extractor saved to {extractor_path}")
    print(f"Preprocessor saved to {preprocessor_path}")
    
    # Plot confusion matrix
    try:
        model.plot_confusion_matrix(X_test, y_test, save_path='models/confusion_matrix.png')
    except:
        print("Could not generate confusion matrix plot")
    
    # Plot feature importance (if Random Forest)
    if model_type == 'random_forest':
        try:
            feature_names = extractor.get_feature_names()
            model.plot_feature_importance(feature_names, top_n=15, 
                                        save_path='models/feature_importance.png')
        except:
            print("Could not generate feature importance plot")


def predict_author(text, model_path='models/author_model.pkl'):
    """
    Predict author of given text
    
    Args:
        text (str): Input text
        model_path (str): Path to saved model
    """
    import joblib
    
    # Load components
    if not os.path.exists(model_path):
        print(f"Model not found: {model_path}")
        print("Please train a model first using: python main.py --mode train")
        return
    
    extractor = joblib.load('models/feature_extractor.pkl')
    preprocessor = joblib.load('models/preprocessor.pkl')
    
    # Create predictor
    predictor = AuthorPredictor(model_path, extractor, preprocessor)
    
    # Make prediction
    predictor.print_prediction(text)


def main():
    """
    Main function
    """
    parser = argparse.ArgumentParser(description='Author Identification System')
    parser.add_argument('--mode', type=str, default='train',
                       choices=['train', 'predict', 'demo'],
                       help='Mode: train, predict, or demo')
    parser.add_argument('--data-dir', type=str, default='data/sample_texts',
                       help='Directory containing training data')
    parser.add_argument('--model-type', type=str, default='random_forest',
                       choices=['naive_bayes', 'random_forest', 'svm', 'logistic'],
                       help='Type of model to train')
    parser.add_argument('--compare', action='store_true',
                       help='Compare multiple models')
    parser.add_argument('--text', type=str, default='',
                       help='Text to predict author for')
    
    args = parser.parse_args()
    
    if args.mode == 'train':
        train_model(args.data_dir, args.model_type, args.compare)
    
    elif args.mode == 'predict':
        if not args.text:
            print("Please provide text using --text argument")
            return
        predict_author(args.text)
    
    elif args.mode == 'demo':
        # Run a complete demo
        print("Running complete demo...")
        
        # Create sample data and train
        sample_dir = 'data/sample_texts'
        create_sample_data(sample_dir)
        train_model(sample_dir, model_type='random_forest', compare=True)
        
        # Make sample prediction
        sample_text = """The sun also rises, and the sun goes down, and hastens to the place where it arose.
        He lived simply. He ate well. He drank well. He worked hard and he played hard too."""
        
        print("\n" + "="*70)
        print("DEMO PREDICTION")
        print("="*70)
        print(f"\nSample text:\n{sample_text}\n")
        predict_author(sample_text)


if __name__ == "__main__":
    main()
