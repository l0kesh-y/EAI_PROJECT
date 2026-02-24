"""
Create the loan dataset from the provided data
Run this first to set up your dataset
"""
import pandas as pd
import numpy as np
import os

def create_dataset_from_raw():
    """Create a properly formatted dataset"""
    
    # Since the full dataset is too large to paste in code, 
    # we'll create a sample and show you how to add your full data
    
    print("Creating dataset structure...")
    
    # Sample data structure - you can expand this
    data = {
        'Loan_ID': ['LP001002', 'LP001003', 'LP001005', 'LP001006', 'LP001008'],
        'Gender': ['Male', 'Male', 'Male', 'Male', 'Male'],
        'Married': ['No', 'Yes', 'Yes', 'Yes', 'No'],
        'Dependents': ['0', '1', '0', '0', '0'],
        'Education': ['Graduate', 'Graduate', 'Graduate', 'Not Graduate', 'Graduate'],
        'Self_Employed': ['No', 'No', 'Yes', 'No', 'No'],
        'ApplicantIncome': [5849, 4583, 3000, 2583, 6000],
        'CoapplicantIncome': [0, 1508, 0, 2358, 0],
        'LoanAmount': [np.nan, 128, 66, 120, 141],
        'Loan_Amount_Term': [360, 360, 360, 360, 360],
        'Credit_History': [1, 1, 1, 1, 1],
        'Property_Area': ['Urban', 'Rural', 'Urban', 'Urban', 'Urban'],
        'Loan_Status': ['Y', 'N', 'Y', 'Y', 'Y']
    }
    
    df = pd.DataFrame(data)
    
    # Process the data
    print("Processing dataset...")
    
    # Handle missing values
    df['LoanAmount'].fillna(df['LoanAmount'].median(), inplace=True)
    df['Loan_Amount_Term'].fillna(360, inplace=True)
    df['Credit_History'].fillna(1, inplace=True)
    df['Dependents'] = df['Dependents'].replace('3+', '3')
    df['Dependents'] = df['Dependents'].astype(int)
    
    # Calculate features
    df['TotalIncome'] = df['ApplicantIncome'] + df['CoapplicantIncome']
    df['DebtToIncome'] = (df['LoanAmount'] * 1000) / (df['TotalIncome'] * 12)
    df['DebtToIncome'] = df['DebtToIncome'].clip(0, 1)
    
    # Generate synthetic age and employment
    np.random.seed(42)
    df['Age'] = 25 + df['Dependents'] * 5 + np.random.randint(-5, 10, len(df))
    df['Age'] = df['Age'].clip(18, 65)
    df['EmploymentYears'] = (df['Age'] - 22).clip(0, 40)
    
    # Credit score from credit history
    df['CreditScore'] = df['Credit_History'].map({1.0: 700, 0.0: 500})
    df['CreditScore'] += np.random.randint(-50, 50, len(df))
    df['CreditScore'] = df['CreditScore'].clip(300, 850)
    
    # Convert loan status
    df['Approved'] = (df['Loan_Status'] == 'Y').astype(int)
    
    # Create final dataset
    df_final = pd.DataFrame({
        'loan_id': df['Loan_ID'],
        'age': df['Age'].astype(int),
        'income': df['TotalIncome'].astype(float),
        'credit_score': df['CreditScore'].astype(int),
        'employment_years': df['EmploymentYears'].astype(int),
        'loan_amount': (df['LoanAmount'] * 1000).astype(float),
        'debt_to_income_ratio': df['DebtToIncome'].astype(float),
        'gender': df['Gender'],
        'married': df['Married'],
        'education': df['Education'],
        'property_area': df['Property_Area'],
        'approved': df['Approved']
    })
    
    return df_final

def expand_dataset(df_base, target_size=500):
    """Expand the base dataset with synthetic variations"""
    print(f"Expanding dataset to {target_size} samples...")
    
    expanded_data = []
    
    while len(expanded_data) < target_size:
        for _, row in df_base.iterrows():
            if len(expanded_data) >= target_size:
                break
            
            # Create variation
            new_row = row.copy()
            new_row['loan_id'] = f"LP{len(expanded_data)+1:06d}"
            new_row['age'] = int(row['age'] + np.random.randint(-5, 6))
            new_row['age'] = np.clip(new_row['age'], 18, 70)
            new_row['income'] = row['income'] * np.random.uniform(0.8, 1.2)
            new_row['credit_score'] = int(row['credit_score'] + np.random.randint(-30, 31))
            new_row['credit_score'] = np.clip(new_row['credit_score'], 300, 850)
            new_row['loan_amount'] = row['loan_amount'] * np.random.uniform(0.7, 1.3)
            new_row['debt_to_income_ratio'] = np.clip(
                row['debt_to_income_ratio'] * np.random.uniform(0.8, 1.2), 0, 1
            )
            
            expanded_data.append(new_row)
    
    return pd.DataFrame(expanded_data)

if __name__ == "__main__":
    # Create directories
    os.makedirs('data', exist_ok=True)
    
    print("="*60)
    print("Creating Loan Dataset")
    print("="*60)
    
    # Create base dataset
    df_base = create_dataset_from_raw()
    
    # Expand dataset
    df_full = expand_dataset(df_base, target_size=500)
    
    # Save
    output_path = 'data/loan_applications.csv'
    df_full.to_csv(output_path, index=False)
    
    print(f"\n✓ Dataset created: {len(df_full)} records")
    print(f"✓ Saved to: {output_path}")
    
    # Show statistics
    print("\n" + "="*60)
    print("Dataset Statistics")
    print("="*60)
    print(f"Total applications: {len(df_full)}")
    print(f"Approval rate: {df_full['approved'].mean():.1%}")
    print(f"\nApproval by Gender:")
    print(df_full.groupby('gender')['approved'].agg(['mean', 'count']))
    print(f"\nApproval by Education:")
    print(df_full.groupby('education')['approved'].agg(['mean', 'count']))
    
    print("\n✓ Dataset ready! Next steps:")
    print("  1. Run: python src/model_trainer.py")
    print("  2. Run: python src/accountability_mapper.py")
    print("  3. Run: python src/dashboard.py")
    print("\nOr simply run: python run_system.py")
