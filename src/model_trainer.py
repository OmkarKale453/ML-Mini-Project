"""
Model Training and Evaluation Module for Author Identification
"""

import numpy as np
import joblib
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, 
    f1_score, classification_report, confusion_matrix
)
import matplotlib.pyplot as plt
import seaborn as sns


class AuthorIdentificationModel:
    """
    Train and evaluate models for author identification
    """
    
    def __init__(self, model_type='random_forest'):
        """
        Initialize model
        
        Args:
            model_type (str): Type of model ('naive_bayes', 'random_forest', 'svm', 'logistic')
        """
        self.model_type = model_type
        self.model = self._create_model(model_type)
        self.is_trained = False
        self.class_names = None
    
    def _create_model(self, model_type):
        """
        Create model based on type
        
        Args:
            model_type (str): Type of model
            
        Returns:
            model: Scikit-learn model instance
        """
        if model_type == 'naive_bayes':
            return MultinomialNB()
        elif model_type == 'random_forest':
            return RandomForestClassifier(n_estimators=100, random_state=42)
        elif model_type == 'svm':
            return SVC(kernel='rbf', random_state=42, probability=True)
        elif model_type == 'logistic':
            return LogisticRegression(max_iter=1000, random_state=42)
        else:
            raise ValueError(f"Unknown model type: {model_type}")
    
    def train(self, X, y, class_names=None):
        """
        Train the model
        
        Args:
            X (array): Feature matrix
            y (array): Target labels
            class_names (list): Names of classes
        """
        # Handle negative values for Naive Bayes
        if self.model_type == 'naive_bayes' and np.any(X < 0):
            X = X - X.min() + 1e-10
        
        self.model.fit(X, y)
        self.is_trained = True
        self.class_names = class_names if class_names else np.unique(y)
        
        print(f"Model trained successfully using {self.model_type}")
    
    def predict(self, X):
        """
        Make predictions
        
        Args:
            X (array): Feature matrix
            
        Returns:
            array: Predicted labels
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        # Handle negative values for Naive Bayes
        if self.model_type == 'naive_bayes' and np.any(X < 0):
            X = X - X.min() + 1e-10
        
        return self.model.predict(X)
    
    def predict_proba(self, X):
        """
        Predict class probabilities
        
        Args:
            X (array): Feature matrix
            
        Returns:
            array: Class probabilities
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        # Handle negative values for Naive Bayes
        if self.model_type == 'naive_bayes' and np.any(X < 0):
            X = X - X.min() + 1e-10
        
        return self.model.predict_proba(X)
    
    def evaluate(self, X_test, y_test):
        """
        Evaluate model performance
        
        Args:
            X_test (array): Test features
            y_test (array): Test labels
            
        Returns:
            dict: Evaluation metrics
        """
        y_pred = self.predict(X_test)
        
        metrics = {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, average='weighted', zero_division=0),
            'recall': recall_score(y_test, y_pred, average='weighted', zero_division=0),
            'f1_score': f1_score(y_test, y_pred, average='weighted', zero_division=0)
        }
        
        print("\n" + "="*50)
        print(f"Model Evaluation - {self.model_type}")
        print("="*50)
        print(f"Accuracy:  {metrics['accuracy']:.4f}")
        print(f"Precision: {metrics['precision']:.4f}")
        print(f"Recall:    {metrics['recall']:.4f}")
        print(f"F1-Score:  {metrics['f1_score']:.4f}")
        print("="*50)
        
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, target_names=self.class_names))
        
        return metrics
    
    def cross_validate(self, X, y, cv=5):
        """
        Perform cross-validation
        
        Args:
            X (array): Feature matrix
            y (array): Target labels
            cv (int): Number of folds
            
        Returns:
            dict: Cross-validation scores
        """
        # Handle negative values for Naive Bayes
        if self.model_type == 'naive_bayes' and np.any(X < 0):
            X = X - X.min() + 1e-10
        
        scores = cross_val_score(self.model, X, y, cv=cv, scoring='accuracy')
        
        print(f"\nCross-Validation Results ({cv}-fold):")
        print(f"Scores: {scores}")
        print(f"Mean Accuracy: {scores.mean():.4f} (+/- {scores.std() * 2:.4f})")
        
        return {
            'scores': scores,
            'mean': scores.mean(),
            'std': scores.std()
        }
    
    def plot_confusion_matrix(self, X_test, y_test, save_path=None):
        """
        Plot confusion matrix
        
        Args:
            X_test (array): Test features
            y_test (array): Test labels
            save_path (str): Path to save the plot
        """
        y_pred = self.predict(X_test)
        cm = confusion_matrix(y_test, y_pred)
        
        plt.figure(figsize=(10, 8))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                    xticklabels=self.class_names,
                    yticklabels=self.class_names)
        plt.title(f'Confusion Matrix - {self.model_type}')
        plt.ylabel('True Label')
        plt.xlabel('Predicted Label')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Confusion matrix saved to {save_path}")
        
        plt.show()
    
    def plot_feature_importance(self, feature_names, top_n=20, save_path=None):
        """
        Plot feature importance (for tree-based models)
        
        Args:
            feature_names (list): Names of features
            top_n (int): Number of top features to display
            save_path (str): Path to save the plot
        """
        if self.model_type != 'random_forest':
            print("Feature importance plot only available for Random Forest")
            return
        
        importances = self.model.feature_importances_
        indices = np.argsort(importances)[-top_n:]
        
        plt.figure(figsize=(10, 8))
        plt.barh(range(len(indices)), importances[indices])
        plt.yticks(range(len(indices)), [feature_names[i] for i in indices])
        plt.xlabel('Feature Importance')
        plt.title(f'Top {top_n} Most Important Features')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Feature importance plot saved to {save_path}")
        
        plt.show()
    
    def save_model(self, filepath):
        """
        Save trained model to disk
        
        Args:
            filepath (str): Path to save the model
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Train the model before saving.")
        
        model_data = {
            'model': self.model,
            'model_type': self.model_type,
            'class_names': self.class_names
        }
        
        joblib.dump(model_data, filepath)
        print(f"Model saved to {filepath}")
    
    def load_model(self, filepath):
        """
        Load trained model from disk
        
        Args:
            filepath (str): Path to the saved model
        """
        model_data = joblib.load(filepath)
        self.model = model_data['model']
        self.model_type = model_data['model_type']
        self.class_names = model_data['class_names']
        self.is_trained = True
        print(f"Model loaded from {filepath}")


def compare_models(X_train, X_test, y_train, y_test, class_names):
    """
    Compare multiple models
    
    Args:
        X_train (array): Training features
        X_test (array): Test features
        y_train (array): Training labels
        y_test (array): Test labels
        class_names (list): Names of classes
        
    Returns:
        dict: Comparison results
    """
    model_types = ['naive_bayes', 'random_forest', 'svm', 'logistic']
    results = {}
    
    print("\n" + "="*70)
    print("COMPARING MULTIPLE MODELS")
    print("="*70)
    
    for model_type in model_types:
        print(f"\nTraining {model_type}...")
        model = AuthorIdentificationModel(model_type=model_type)
        model.train(X_train, y_train, class_names=class_names)
        metrics = model.evaluate(X_test, y_test)
        results[model_type] = metrics
    
    # Display comparison
    print("\n" + "="*70)
    print("MODEL COMPARISON SUMMARY")
    print("="*70)
    print(f"{'Model':<20} {'Accuracy':<12} {'Precision':<12} {'Recall':<12} {'F1-Score':<12}")
    print("-"*70)
    
    for model_type, metrics in results.items():
        print(f"{model_type:<20} {metrics['accuracy']:<12.4f} "
              f"{metrics['precision']:<12.4f} {metrics['recall']:<12.4f} "
              f"{metrics['f1_score']:<12.4f}")
    
    print("="*70)
    
    # Find best model
    best_model = max(results.items(), key=lambda x: x[1]['accuracy'])
    print(f"\nBest Model: {best_model[0]} (Accuracy: {best_model[1]['accuracy']:.4f})")
    
    return results


if __name__ == "__main__":
    # Example usage with dummy data
    from sklearn.datasets import make_classification
    
    # Generate dummy data
    X, y = make_classification(n_samples=200, n_features=50, n_informative=30,
                               n_classes=3, random_state=42)
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    class_names = ['Author A', 'Author B', 'Author C']
    
    # Train and evaluate a single model
    model = AuthorIdentificationModel(model_type='random_forest')
    model.train(X_train, y_train, class_names=class_names)
    model.evaluate(X_test, y_test)
    
    # Compare multiple models
    compare_models(X_train, X_test, y_train, y_test, class_names)
