"""
Paste your full loan dataset here and run this script to create the CSV file
"""
import pandas as pd
from io import StringIO

# Paste your full dataset here (tab-separated)
# Copy everything from your message including the header row
loan_data = """Loan_ID	Gender	Married	Dependents	Education	Self_Employed	ApplicantIncome	CoapplicantIncome	LoanAmount	Loan_Amount_Term	Credit_History	Property_Area	Loan_Status
LP001002	Male	No	0	Graduate	No	5849	0		360	1	Urban	Y
LP001003	Male	Yes	1	Graduate	No	4583	1508	128	360	1	Rural	N"""

# Add the rest of your data here...
# For now, I'll create a script that you can paste the full data into

print("Please paste your full dataset into this file between the triple quotes above.")
print("Then run: python paste_dataset.py")
print("\nThe dataset will be saved to data/loan_data_raw.csv")

# Save to file
df = pd.read_csv(StringIO(loan_data), sep='\t')
df.to_csv('data/loan_data_raw.csv', index=False)
print(f"\n✓ Saved {len(df)} records to data/loan_data_raw.csv")
