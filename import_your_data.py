"""
Import Your Loan Dataset
========================
This script helps you import the loan dataset you provided.

Instructions:
1. Save your dataset as a text file (e.g., 'my_loan_data.txt')
2. Make sure it's tab-separated with headers
3. Run this script and provide the filename

Or paste the data directly into this script below.
"""

import pandas as pd
import numpy as np
import os
from io import StringIO

def import_from_file(filepath):
    """Import dataset from a file"""
    print(f"Reading data from {filepath}...")
    
    try:
        # Try tab-separated
        df = pd.read_csv(filepath, sep='\t')
        print(f"✓ Loaded {len(df)} records")
        return df
    except:
        try:
            # Try comma-separated
            df = pd.read_csv(filepath)
            print(f"✓ Loaded {len(df)} records")
            return df
        except Exception as e:
            print(f"✗ Error reading file: {e}")
            return None

def import_from_string(data_string):
    """Import dataset from a string"""
    print("Reading data from string...")
    
    try:
        df = pd.read_csv(StringIO(data_string), sep='\t')
        print(f"✓ Loaded {len(df)} records")
        return df
    except Exception as e:
        print(f"✗ Error parsing data: {e}")
        return None

def process_loan_data(df):
    """Process and clean the loan dataset"""
    print("\nProcessing dataset...")
    
    df_clean = df.copy()
    
    # Handle missing values
    print("  - Handling missing values...")
    df_clean['LoanAmount'].fillna(df_clean['LoanAmount'].median(), inplace=True)
    df_clean['Loan_Amount_Term'].fillna(360, inplace=True)
    df_clean['Credit_History'].fillna(1, inplace=True)
    df_clean['Self_Employed'].fillna('No', inplace=True)
    df_clean['Dependents'].replace('3+', '3', inplace=True)
    df_clean['Dependents'].fillna('0', inplace=True)
    df_clean['Gender'].fillna('Male', inplace=True)
    df_clean['Married'].fillna('No', inplace=True)
    
    # Convert types
    print("  - Converting data types...")
    df_clean['Dependents'] = df_clean['Dependents'].astype(int)
    df_clean['LoanAmount'] = df_clean['LoanAmount'].astype(float)
    df_clean['Loan_Amount_Term'] = df_clean['Loan_Amount_Term'].astype(float)
    df_clean['Credit_History'] = df_clean['Credit_History'].astype(float)
    
    # Calculate features
    print("  - Calculating derived features...")
    df_clean['TotalIncome'] = df_clean['ApplicantIncome'] + df_clean['CoapplicantIncome']
    df_clean['DebtToIncome'] = (df_clean['LoanAmount'] * 1000) / (df_clean['TotalIncome'] * 12)
    df_clean['DebtToIncome'] = df_clean['DebtToIncome'].fillna(0).clip(0, 1)
    
    # Generate age (synthetic based on dependents and income)
    print("  - Generating synthetic age data...")
    np.random.seed(42)
    base_age = 25 + df_clean['Dependents'] * 5
    income_factor = (df_clean['TotalIncome'] / 50000).clip(0, 2) * 5
    df_clean['Age'] = (base_age + income_factor + np.random.randint(-5, 10, len(df_clean))).astype(int)
    df_clean['Age'] = df_clean['Age'].clip(18, 70)
    
    # Generate employment years
    df_clean['EmploymentYears'] = (df_clean['Age'] - 22).clip(0, 45)
    
    # Generate credit score from credit history
    print("  - Generating credit scores...")
    df_clean['CreditScore'] = df_clean['Credit_History'].map({1.0: 700, 0.0: 500})
    df_clean['CreditScore'] += np.random.randint(-50, 50, len(df_clean))
    df_clean['CreditScore'] = df_clean['CreditScore'].clip(300, 850).astype(int)
    
    # Convert loan status
    df_clean['Approved'] = (df_clean['Loan_Status'] == 'Y').astype(int)
    
    # Create final dataset
    print("  - Creating final dataset...")
    df_final = pd.DataFrame({
        'loan_id': df_clean['Loan_ID'],
        'age': df_clean['Age'],
        'income': df_clean['TotalIncome'],
        'credit_score': df_clean['CreditScore'],
        'employment_years': df_clean['EmploymentYears'],
        'loan_amount': df_clean['LoanAmount'] * 1000,  # Convert to dollars
        'debt_to_income_ratio': df_clean['DebtToIncome'],
        'gender': df_clean['Gender'],
        'married': df_clean['Married'],
        'education': df_clean['Education'],
        'property_area': df_clean['Property_Area'],
        'approved': df_clean['Approved']
    })
    
    return df_final

def show_statistics(df):
    """Display dataset statistics"""
    print("\n" + "="*60)
    print("Dataset Statistics")
    print("="*60)
    print(f"Total applications: {len(df)}")
    print(f"Approval rate: {df['approved'].mean():.1%}")
    
    print("\nApproval by Gender:")
    print(df.groupby('gender')['approved'].agg(['mean', 'count']))
    
    print("\nApproval by Education:")
    print(df.groupby('education')['approved'].agg(['mean', 'count']))
    
    print("\nApproval by Property Area:")
    print(df.groupby('property_area')['approved'].agg(['mean', 'count']))
    
    print("\nApproval by Marital Status:")
    print(df.groupby('married')['approved'].agg(['mean', 'count']))
    
    print("\nIncome Statistics:")
    print(df['income'].describe())
    
    print("\nCredit Score Distribution:")
    print(df['credit_score'].describe())

def main():
    print("="*60)
    print("Loan Dataset Importer")
    print("="*60)
    
    # Create directories
    os.makedirs('data', exist_ok=True)
    
    # Option 1: Import from file
    print("\nOption 1: Import from file")
    print("Place your dataset file in this directory and enter the filename")
    print("(or press Enter to skip)")
    
    filename = input("Filename (e.g., loan_data.txt): ").strip()
    
    df_raw = None
    
    if filename and os.path.exists(filename):
        df_raw = import_from_file(filename)
    else:
        print("\nNo file provided or file not found.")
        print("\nOption 2: Using sample data")
        print("Edit this script and paste your data in the 'sample_data' variable below")
        
        # You can paste your data here
        sample_data = """Loan_ID	Gender	Married	Dependents	Education	Self_Employed	ApplicantIncome	CoapplicantIncome	LoanAmount	Loan_Amount_Term	Credit_History	Property_Area	Loan_Status
LP001002	Male	No	0	Graduate	No	5849	0		360	1	Urban	Y
LP001003	Male	Yes	1	Graduate	No	4583	1508	128	360	1	Rural	N"""
        
        df_raw = import_from_string(sample_data)
    
    if df_raw is None:
        print("\n✗ Failed to import data")
        return
    
    # Process the data
    df_processed = process_loan_data(df_raw)
    
    # Save
    output_path = 'data/loan_applications.csv'
    df_processed.to_csv(output_path, index=False)
    print(f"\n✓ Processed dataset saved to {output_path}")
    
    # Show statistics
    show_statistics(df_processed)
    
    print("\n" + "="*60)
    print("✓ Import Complete!")
    print("="*60)
    print("\nNext steps:")
    print("  1. Run: python src/model_trainer.py")
    print("  2. Run: python src/accountability_mapper.py")
    print("  3. Run: python src/dashboard.py")
    print("\nOr simply run: python run_system.py")

if __name__ == "__main__":
    main()
