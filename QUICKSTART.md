# Quick Start Guide

## Get Up and Running in 3 Minutes

### Step 1: Install Dependencies (30 seconds)
```bash
pip install -r requirements.txt
```

### Step 2: Create Dataset (30 seconds)
```bash
python create_dataset.py
```

This creates a sample loan dataset with 500 applications.

### Step 3: Run Everything (2 minutes)
```bash
python run_system.py
```

This will:
1. ✓ Process the dataset
2. ✓ Train the AI model
3. ✓ Run accountability audits
4. ✓ Launch the web dashboard

### Step 4: Open Dashboard
Open your browser and go to:
```
http://localhost:5000
```

## What You'll See

### 1. Overview Tab
- System statistics
- Approval rates
- Confidence metrics
- Issue tracking

### 2. New Application Tab
Try evaluating a loan application:
- Age: 35
- Income: 60000
- Credit Score: 720
- Employment Years: 10
- Loan Amount: 50000
- Debt-to-Income: 0.3

Click "Evaluate Application" to see:
- Approval/Denial decision
- Confidence score
- Automatic audit trail creation

### 3. Audit Trail Tab
See all processed applications with:
- Decision outcomes
- Responsible stakeholders
- Severity levels
- Timestamps

### 4. Fairness Metrics Tab
View demographic analysis:
- Approval rates by group
- Bias detection
- Fairness indicators

### 5. Decision Rules Tab
Understand how the AI makes decisions:
- Human-readable rules
- Feature importance
- Decision tree logic

## Using Your Own Dataset

If you have the loan dataset from your message:

1. Open `paste_dataset.py`
2. Paste your full dataset between the triple quotes
3. Run:
```bash
python paste_dataset.py
python src/process_loan_data.py
python run_system.py
```

## Troubleshooting

### Port Already in Use
If port 5000 is busy, edit `src/dashboard.py` line 95:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001
```

### Missing Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Dataset Issues
If you see errors, regenerate the dataset:
```bash
python create_dataset.py
```

## Next Steps

1. **Explore the Dashboard** - Try different loan applications
2. **Review Audit Trail** - See how decisions are tracked
3. **Check Fairness Metrics** - Understand bias detection
4. **Read Decision Rules** - Learn how the AI thinks

## Key Features to Try

### Test Different Scenarios
- **High Risk**: Low credit score (500), high debt ratio (0.6)
- **Low Risk**: High credit score (800), low debt ratio (0.2)
- **Edge Case**: Very high loan amount (100000)

### Watch Accountability Mapping
Each decision automatically identifies:
- Which stakeholder is responsible
- Why they're accountable
- Severity level of issues

### Monitor Fairness
The system tracks:
- Approval rates across demographics
- Potential bias indicators
- Fairness violations

## Support

For issues or questions:
1. Check the README.md
2. Review the code comments
3. Examine the audit logs in `logs/`

## Architecture

```
User Input → Dashboard → Model → Prediction
                ↓
         Accountability Mapper
                ↓
         Audit Trail Logger
                ↓
         Stakeholder Database
```

Every decision is:
1. Made by the AI model
2. Mapped to responsible parties
3. Logged with full details
4. Available for audit

Enjoy exploring the AI Accountability System!
