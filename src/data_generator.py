"""
Data Generator for Loan Approval Dataset
Creates synthetic data with potential bias indicators
"""
import pandas as pd
import numpy as np
import os

np.random.seed(42)

def generate_loan_dataset(n_samples=1000):
    """Generate synthetic loan application dataset"""
    
    # Generate demographic and financial features
    age = np.random.randint(18, 70, n_samples)
    income = np.random.normal(50000, 25000, n_samples).clip(15000, 150000)
    credit_score = np.random.normal(650, 100, n_samples).clip(300, 850)
    employment_years = np.random.randint(0, 30, n_samples)
    loan_amount = np.random.normal(25000, 15000, n_samples).clip(5000, 100000)
    debt_to_income = np.random.uniform(0.1, 0.6, n_samples)
    gender = np.random.choice(['Male', 'Female'], n_samples)
    ethnicity = np.random.choice(['Group_A', 'Group_B', 'Group_C', 'Group_D'], n_samples)
    
    # Create approval logic with intentional bias for demonstration
    approval_score = (
        (income / 1000) * 0.3 +
        (credit_score / 10) * 0.4 +
        (employment_years) * 2 +
        (age / 10) * 1.5 -
        (debt_to_income * 100) * 0.5 -
        (loan_amount / 1000) * 0.2
    )
    
    # Add bias: slightly favor one demographic group
    bias_factor = np.where(ethnicity == 'Group_A', 5, 0)
    approval_score += bias_factor
    
    # Convert to binary approval
    threshold = np.percentile(approval_score, 40)
    approved = (approval_score > threshold).astype(int)
    
    # Create DataFrame
    df = pd.DataFrame({
        'age': age.astype(int),
        'income': income.round(2),
        'credit_score': credit_score.round(0).astype(int),
        'employment_years': employment_years,
        'loan_amount': loan_amount.round(2),
        'debt_to_income_ratio': debt_to_income.round(3),
        'gender': gender,
        'ethnicity': ethnicity,
        'approved': approved
    })
    
    return df

def analyze_dataset_bias(df):
    """Analyze dataset for potential biases"""
    print("\n=== Dataset Bias Analysis ===")
    print(f"Total samples: {len(df)}")
    print(f"\nApproval rate: {df['approved'].mean():.2%}")
    
    print("\n--- Approval by Ethnicity ---")
    ethnicity_stats = df.groupby('ethnicity')['approved'].agg(['mean', 'count'])
    print(ethnicity_stats)
    
    print("\n--- Approval by Gender ---")
    gender_stats = df.groupby('gender')['approved'].agg(['mean', 'count'])
    print(gender_stats)
    
    # Flag potential bias
    ethnicity_approval_rates = df.groupby('ethnicity')['approved'].mean()
    max_diff = ethnicity_approval_rates.max() - ethnicity_approval_rates.min()
    
    if max_diff > 0.1:
        print(f"\n⚠️  WARNING: Significant approval rate difference detected: {max_diff:.2%}")
        print("   Data Provider should be flagged for review")
    
    return ethnicity_stats, gender_stats

if __name__ == "__main__":
    # Create directories
    os.makedirs('data', exist_ok=True)
    
    # Generate dataset
    print("Generating loan approval dataset...")
    df = generate_loan_dataset(1000)
    
    # Save dataset
    df.to_csv('data/loan_applications.csv', index=False)
    print(f"✓ Dataset saved to data/loan_applications.csv")
    
    # Analyze for bias
    analyze_dataset_bias(df)
    
    print("\n✓ Data generation complete!")
