"""
Test the Faulkner vs Shakespeare model
"""
import sys
sys.path.append('.')

from src.predictor import AuthorPredictor
import joblib

# Load components
print("Loading model components...")
extractor = joblib.load('models/feature_extractor.pkl')
preprocessor = joblib.load('models/preprocessor.pkl')

# Create predictor
predictor = AuthorPredictor('models/author_model.pkl', extractor, preprocessor)

print("\n" + "="*70)
print("Testing Faulkner vs Shakespeare Author Identification")
print("="*70)

# Test texts
test_texts = [
    {
        "text": "The man walked slowly through the dusty street, his shadow long behind him in the afternoon light. Memory is a strange thing, he thought.",
        "expected": "Faulkner-style"
    },
    {
        "text": "To thine own self be true, and it must follow, as the night the day, thou canst not then be false to any man.",
        "expected": "Shakespeare-style"
    },
    {
        "text": "The past is never dead. It is not even past. We labor in webs spun long before we were born.",
        "expected": "Faulkner-style"
    },
    {
        "text": "What a piece of work is man! How noble in reason, how infinite in faculty! In form and moving how express and admirable!",
        "expected": "Shakespeare-style"
    },
    {
        "text": "The clock ticked on in the silence, measuring out the seconds and minutes of a life that stretched behind and ahead, endless and unchanging.",
        "expected": "Faulkner-style"
    }
]

# Test each text
for i, test in enumerate(test_texts, 1):
    print(f"\n{'='*70}")
    print(f"Test {i} ({test['expected']})")
    print(f"{'='*70}")
    print(f"\nText: {test['text'][:100]}...")
    
    # Get prediction
    author, probs = predictor.predict_author(test['text'], return_probabilities=True)
    
    print(f"\nPredicted: {author}")
    print(f"Confidence: {max(probs.values()):.2%}")
    print("\nProbabilities:")
    for auth, prob in sorted(probs.items(), key=lambda x: x[1], reverse=True):
        bar = "#" * int(prob * 50)
        print(f"  {auth:25} {prob:>6.2%} {bar}")

print("\n" + "="*70)
print("Testing Complete!")
print("="*70)
