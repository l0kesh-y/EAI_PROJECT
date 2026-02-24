# Using Your Loan Dataset

## Quick Method: Copy-Paste Your Data

### Step 1: Save Your Dataset
1. Copy all the loan data from your message (including the header row)
2. Save it as a text file named `my_loan_data.txt` in this directory
3. Make sure it's tab-separated (columns separated by tabs)

### Step 2: Import the Data
Run this command:
```bash
python import_your_data.py
```

When prompted, enter: `my_loan_data.txt`

### Step 3: Run the System
```bash
python run_system.py
```

That's it! Your data will be processed and the dashboard will launch.

## Alternative Method: Paste Directly in Code

### Option A: Edit import_your_data.py

1. Open `import_your_data.py` in a text editor
2. Find the `sample_data` variable (around line 150)
3. Replace the sample data with your full dataset
4. Save the file
5. Run: `python import_your_data.py`

### Option B: Edit paste_dataset.py

1. Open `paste_dataset.py`
2. Paste your full dataset between the triple quotes
3. Save and run: `python paste_dataset.py`
4. Then run: `python src/process_loan_data.py`

## Your Dataset Format

Your data should look like this:
```
Loan_ID	Gender	Married	Dependents	Education	Self_Employed	ApplicantIncome	CoapplicantIncome	LoanAmount	Loan_Amount_Term	Credit_History	Property_Area	Loan_Status
LP001002	Male	No	0	Graduate	No	5849	0		360	1	Urban	Y
LP001003	Male	Yes	1	Graduate	No	4583	1508	128	360	1	Rural	N
...
```

## What Gets Processed

The import script will:

1. **Load your data** - Read all loan applications
2. **Clean missing values** - Fill in blanks intelligently
3. **Calculate features** - Derive additional metrics
4. **Generate synthetic data** - Add age and employment years
5. **Create credit scores** - Map from credit history
6. **Format for model** - Convert to standard format

## Processed Features

Your dataset will be transformed to include:

- `loan_id` - Original loan ID
- `age` - Estimated from dependents and income
- `income` - Total (applicant + coapplicant)
- `credit_score` - Derived from credit history
- `employment_years` - Estimated from age
- `loan_amount` - Converted to dollars
- `debt_to_income_ratio` - Calculated metric
- `gender` - Original gender
- `married` - Marital status
- `education` - Education level
- `property_area` - Property location
- `approved` - Y/N converted to 1/0

## Data Quality Checks

The system will:
- ✓ Handle missing loan amounts
- ✓ Fill missing credit history
- ✓ Convert "3+" dependents to 3
- ✓ Calculate debt-to-income ratios
- ✓ Clip values to reasonable ranges

## After Import

You'll see statistics like:
```
Total applications: 614
Approval rate: 68.7%

Approval by Gender:
        mean  count
Female  0.65    112
Male    0.69    502

Approval by Education:
              mean  count
Graduate      0.71    480
Not Graduate  0.58    134
```

## Troubleshooting

### "File not found"
- Make sure the file is in the same directory
- Check the filename spelling
- Try using the full path

### "Error parsing data"
- Ensure columns are tab-separated
- Check that the header row is included
- Verify no extra blank lines

### "KeyError" or "Column not found"
- Make sure all required columns are present
- Check column names match exactly
- Verify the data format

## Full Dataset Columns Required

Your dataset must have these columns:
1. Loan_ID
2. Gender
3. Married
4. Dependents
5. Education
6. Self_Employed
7. ApplicantIncome
8. CoapplicantIncome
9. LoanAmount
10. Loan_Amount_Term
11. Credit_History
12. Property_Area
13. Loan_Status

## Example: Complete Workflow

```bash
# 1. Save your data as my_loan_data.txt

# 2. Import it
python import_your_data.py
# Enter: my_loan_data.txt

# 3. Train model with your data
python src/model_trainer.py

# 4. Run accountability audit
python src/accountability_mapper.py

# 5. Launch dashboard
python src/dashboard.py

# 6. Open browser to http://localhost:5000
```

## Verify Your Data

After import, check:
```bash
# View first few rows
python -c "import pandas as pd; df = pd.read_csv('data/loan_applications.csv'); print(df.head())"

# Check statistics
python -c "import pandas as pd; df = pd.read_csv('data/loan_applications.csv'); print(df.describe())"

# Count records
python -c "import pandas as pd; df = pd.read_csv('data/loan_applications.csv'); print(f'Total: {len(df)} records')"
```

## Benefits of Using Your Data

With your actual dataset:
- ✓ Real-world loan patterns
- ✓ Actual approval rates
- ✓ True demographic distributions
- ✓ Genuine bias detection
- ✓ Authentic fairness metrics

## Sample Data vs Your Data

**Sample Data (current):**
- 500 synthetic records
- Simplified patterns
- Demo purposes

**Your Data:**
- 614+ real records
- Complex patterns
- Production-ready

## Next Steps After Import

1. **Review Statistics** - Check the data summary
2. **Train Model** - Build classifier on your data
3. **Analyze Fairness** - Check for bias
4. **Test Dashboard** - Try real applications
5. **Review Audit Trail** - See accountability mapping

## Need Help?

If you encounter issues:
1. Check the error message
2. Verify your data format
3. Try the sample data first
4. Review the troubleshooting section

## Quick Reference

```bash
# Import your data
python import_your_data.py

# Or use the automated script
python run_system.py

# Or step by step
python create_dataset.py          # Skip if using your data
python src/model_trainer.py       # Train on your data
python src/accountability_mapper.py
python src/dashboard.py
```

Your data will make the system more accurate and realistic!
