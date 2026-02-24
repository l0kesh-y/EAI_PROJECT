"""
Process the provided loan dataset and prepare it for the accountability system
"""
import pandas as pd
import numpy as np
import os

# Your loan dataset (paste the data here)
loan_data_raw = """Loan_ID	Gender	Married	Dependents	Education	Self_Employed	ApplicantIncome	CoapplicantIncome	LoanAmount	Loan_Amount_Term	Credit_History	Property_Area	Loan_Status
LP001002	Male	No	0	Graduate	No	5849	0		360	1	Urban	Y
LP001003	Male	Yes	1	Graduate	No	4583	1508	128	360	1	Rural	N
LP001005	Male	Yes	0	Graduate	Yes	3000	0	66	360	1	Urban	Y
LP001006	Male	Yes	0	Not Graduate	No	2583	2358	120	360	1	Urban	Y
LP001008	Male	No	0	Graduate	No	6000	0	141	360	1	Urban	Y
LP001011	Male	Yes	2	Graduate	Yes	5417	4196	267	360	1	Urban	Y
LP001013	Male	Yes	0	Not Graduate	No	2333	1516	95	360	1	Urban	Y
LP001014	Male	Yes	3	Graduate	No	3036	2504	158	360	0	Semiurban	N
LP001018	Male	Yes	2	Graduate	No	4006	1526	168	360	1	Urban	Y
LP001020	Male	Yes	1	Graduate	No	12841	10968	349	360	1	Semiurban	N"""

def load_and_clean_data(file_path=None):
    """Load and clean the loan dataset"""
    if file_path and os.path.exists(file_path):
        # Load from file if provided
        df = pd.read_csv(file_path, sep='\t')
    else:
        # Parse the raw data string
        from io import StringIO
        df = pd.read_csv(StringIO(loan_data_raw), sep='\t')
    
    print(f"Loaded {len(df)} loan applications")
    
    # Clean and transform data
    df_clean = df.copy()
    
    # Handle missing values
    df_clean['LoanAmount'].fillna(df_clean['LoanAmount'].median(), inplace=True)
    df_clean['Loan_Amount_Term'].fillna(360, inplace=True)
    df_clean['Credit_History'].fillna(1, inplace=True)
    df_clean['Self_Employed'].fillna('No', inplace=True)
    df_clean['Dependents'].replace('3+', '3', inplace=True)
    df_clean['Dependents'].fillna('0', inplace=True)
    
    # Convert to numeric
    df_clean['Dependents'] = df_clean['Dependents'].astype(int)
    df_clean['LoanAmount'] = df_clean['LoanAmount'].astype(float)
    df_clean['Loan_Amount_Term'] = df_clean['Loan_Amount_Term'].astype(float)
    df_clean['Credit_History'] = df_clean['Credit_History'].astype(float)
    
    # Calculate total income
    df_clean['TotalIncome'] = df_clean['ApplicantIncome'] + df_clean['CoapplicantIncome']
    
    # Calculate debt to income ratio
    df_clean['DebtToIncome'] = (df_clean['LoanAmount'] * 1000) / (df_clean['TotalIncome'] * 12)
    df_clean['DebtToIncome'].fillna(0, inplace=True)
    
    # Estimate age based on employment and dependents (synthetic)
    np.random.seed(42)
    df_clean['Age'] = 25 + df_clean['Dependents'] * 5 + np.random.randint(-5, 10, len(df_clean))
    df_clean['Age'] = df_clean['Age'].clip(18, 65)
    
    # Estimate employment years (synthetic)
    df_clean['EmploymentYears'] = (df_clean['Age'] - 22).clip(0, 40)
    
    # Convert loan status to binary
    df_clean['Approved'] = (df_clean['Loan_Status'] == 'Y').astype(int)
    
    # Convert credit history to score (synthetic mapping)
    df_clean['CreditScore'] = df_clean['Credit_History'].map({1.0: 700, 0.0: 500})
    df_clean['CreditScore'] += np.random.randint(-50, 50, len(df_clean))
    df_clean['CreditScore'] = df_clean['CreditScore'].clip(300, 850)
    
    return df_clean

def prepare_for_model(df):
    """Prepare dataset in the format expected by the model"""
    df_model = pd.DataFrame({
        'loan_id': df['Loan_ID'],
        'age': df['Age'].astype(int),
        'income': df['TotalIncome'].astype(float),
        'credit_score': df['CreditScore'].astype(int),
        'employment_years': df['EmploymentYears'].astype(int),
        'loan_amount': df['LoanAmount'].astype(float) * 1000,  # Convert to dollars
        'debt_to_income_ratio': df['DebtToIncome'].clip(0, 1).astype(float),
        'gender': df['Gender'],
        'married': df['Married'],
        'education': df['Education'],
        'property_area': df['Property_Area'],
        'approved': df['Approved']
    })
    
    return df_model

def analyze_dataset(df):
    """Analyze the dataset for insights"""
    print("\n=== Dataset Analysis ===")
    print(f"Total applications: {len(df)}")
    print(f"Approval rate: {df['approved'].mean():.2%}")
    
    print("\n--- Approval by Gender ---")
    print(df.groupby('gender')['approved'].agg(['mean', 'count', 'sum']))
    
    print("\n--- Approval by Education ---")
    print(df.groupby('education')['approved'].agg(['mean', 'count', 'sum']))
    
    print("\n--- Approval by Property Area ---")
    print(df.groupby('property_area')['approved'].agg(['mean', 'count', 'sum']))
    
    print("\n--- Approval by Marital Status ---")
    print(df.groupby('married')['approved'].agg(['mean', 'count', 'sum']))
    
    print("\n--- Summary Statistics ---")
    print(df[['age', 'income', 'credit_score', 'loan_amount', 'debt_to_income_ratio']].describe())

if __name__ == "__main__":
    # Create directories
    os.makedirs('data', exist_ok=True)
    
    print("Processing loan dataset...")
    
    # Load and clean data
    df_clean = load_and_clean_data()
    
    # Prepare for model
    df_model = prepare_for_model(df_clean)
    
    # Save processed dataset
    output_path = 'data/loan_applications.csv'
    df_model.to_csv(output_path, index=False)
    print(f"\n✓ Processed dataset saved to {output_path}")
    
    # Analyze dataset
    analyze_dataset(df_model)
    
    print("\n✓ Data processing complete!")
    print("\nNext steps:")
    print("1. Run: python src/model_trainer.py")
    print("2. Run: python src/accountability_mapper.py")
    print("3. Run: python src/dashboard.py")
