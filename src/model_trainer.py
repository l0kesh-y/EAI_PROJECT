"""
Model Trainer - Builds interpretable Decision Tree classifier
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import pickle
import os
import json

class TransparentModelTrainer:
    def __init__(self, max_depth=5):
        self.model = DecisionTreeClassifier(
            max_depth=max_depth,
            min_samples_split=50,
            min_samples_leaf=20,
            random_state=42
        )
        self.feature_names = None
        self.decision_rules = None
        
    def train(self, X_train, y_train):
        """Train the decision tree model"""
        self.feature_names = X_train.columns.tolist()
        self.model.fit(X_train, y_train)
        print("✓ Model trained successfully")
        
    def evaluate(self, X_test, y_test):
        """Evaluate model performance"""
        y_pred = self.model.predict(X_test)
        
        print("\n=== Model Performance ===")
        print(classification_report(y_test, y_pred, target_names=['Denied', 'Approved']))
        
        cm = confusion_matrix(y_test, y_pred)
        print("\nConfusion Matrix:")
        print(cm)
        
        return y_pred
    
    def extract_decision_rules(self):
        """Extract human-readable decision rules"""
        rules = export_text(self.model, feature_names=self.feature_names)
        self.decision_rules = rules
        return rules
    
    def visualize_tree(self, save_path='models/decision_tree.png'):
        """Visualize the decision tree"""
        plt.figure(figsize=(20, 10))
        plot_tree(self.model, 
                  feature_names=self.feature_names,
                  class_names=['Denied', 'Approved'],
                  filled=True,
                  rounded=True,
                  fontsize=10)
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"✓ Decision tree visualization saved to {save_path}")
        
    def get_feature_importance(self):
        """Get feature importance scores"""
        importance = pd.DataFrame({
            'feature': self.feature_names,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        return importance
    
    def save_model(self, path='models/loan_model.pkl'):
        """Save trained model"""
        with open(path, 'wb') as f:
            pickle.dump(self.model, f)
        print(f"✓ Model saved to {path}")

def calculate_fairness_metrics(df, y_pred, sensitive_attr='gender'):
    """Calculate fairness metrics across demographic groups"""
    df_eval = df.copy()
    df_eval['predicted'] = y_pred
    
    print(f"\n=== Fairness Analysis by {sensitive_attr} ===")
    
    fairness_metrics = {}
    for group in df_eval[sensitive_attr].unique():
        group_data = df_eval[df_eval[sensitive_attr] == group]
        
        # True Positive Rate (Equal Opportunity)
        true_positives = ((group_data['approved'] == 1) & (group_data['predicted'] == 1)).sum()
        actual_positives = (group_data['approved'] == 1).sum()
        tpr = true_positives / actual_positives if actual_positives > 0 else 0
        
        # Positive Prediction Rate (Demographic Parity)
        ppr = (group_data['predicted'] == 1).mean()
        
        fairness_metrics[group] = {
            'true_positive_rate': tpr,
            'positive_prediction_rate': ppr,
            'sample_size': len(group_data)
        }
        
        print(f"\n{group}:")
        print(f"  True Positive Rate: {tpr:.3f}")
        print(f"  Positive Prediction Rate: {ppr:.3f}")
        print(f"  Sample Size: {len(group_data)}")
    
    # Check for fairness violations
    tpr_values = [m['true_positive_rate'] for m in fairness_metrics.values()]
    tpr_diff = max(tpr_values) - min(tpr_values)
    
    if tpr_diff > 0.1:
        print(f"\n⚠️  FAIRNESS VIOLATION: TPR difference = {tpr_diff:.3f}")
        print("   Lead Developer should review model logic")
    
    return fairness_metrics

if __name__ == "__main__":
    # Create directories
    os.makedirs('models', exist_ok=True)
    
    # Load data
    print("Loading dataset...")
    df = pd.read_csv('data/loan_applications.csv')
    
    # Prepare features
    feature_cols = ['age', 'income', 'credit_score', 'employment_years', 
                    'loan_amount', 'debt_to_income_ratio']
    X = df[feature_cols]
    y = df['approved']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Train model
    print("\nTraining interpretable Decision Tree model...")
    trainer = TransparentModelTrainer(max_depth=5)
    trainer.train(X_train, y_train)
    
    # Evaluate
    y_pred = trainer.evaluate(X_test, y_test)
    
    # Extract decision rules
    print("\n=== Decision Rules ===")
    rules = trainer.extract_decision_rules()
    print(rules[:500] + "...")  # Print first 500 chars
    
    # Save rules
    with open('models/decision_rules.txt', 'w') as f:
        f.write(rules)
    print("✓ Decision rules saved to models/decision_rules.txt")
    
    # Feature importance
    print("\n=== Feature Importance ===")
    importance = trainer.get_feature_importance()
    print(importance)
    
    # Visualize tree
    trainer.visualize_tree()
    
    # Calculate fairness metrics
    df_test = df.iloc[X_test.index]
    fairness_metrics = calculate_fairness_metrics(df_test, y_pred)
    
    # Save fairness metrics
    with open('models/fairness_metrics.json', 'w') as f:
        json.dump(fairness_metrics, f, indent=2)
    
    # Save model
    trainer.save_model()
    
    print("\n✓ Model training complete!")
