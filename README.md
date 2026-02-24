# AI Accountability Mapping System

An interpretable Machine Learning system that creates a clear audit trail for AI decisions, ensuring transparency and accountability.

## Features
- Transparent Decision Tree classifier for loan approval
- Responsibility mapping across stakeholders
- Bias detection and fairness metrics
- Interactive web dashboard for decision tracking
- Full audit trail with stakeholder accountability
- Real-time loan application evaluation

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Option A: Use Your Dataset
If you have the loan dataset, paste it into `paste_dataset.py` and run:
```bash
python paste_dataset.py
python src/process_loan_data.py
```

### 2. Option B: Generate Sample Dataset
```bash
python create_dataset.py
```

### 3. Run Complete System
```bash
python run_system.py
```

This will:
- Process/generate the dataset
- Train the interpretable model
- Run accountability mapping
- Launch the web dashboard at http://localhost:5000

## Manual Step-by-Step Usage

1. Create dataset: `python create_dataset.py`
2. Train model: `python src/model_trainer.py`
3. Run audit: `python src/accountability_mapper.py`
4. Launch dashboard: `python src/dashboard.py`
5. Open browser: http://localhost:5000

## Dashboard Features

### Overview Tab
- Total decisions processed
- Approval rate statistics
- Average confidence scores
- High severity issue tracking

### New Application Tab
- Interactive form for loan applications
- Real-time prediction with confidence scores
- Automatic accountability mapping
- Instant audit trail creation

### Audit Trail Tab
- Complete history of all decisions
- Stakeholder accountability mapping
- Severity level indicators
- Timestamp tracking

### Fairness Metrics Tab
- Demographic group analysis
- True positive rate comparison
- Positive prediction rate tracking
- Bias detection alerts

### Decision Rules Tab
- Human-readable decision tree rules
- Feature importance visualization
- Model transparency documentation

## Project Structure
- `data/` - Loan datasets
- `src/` - Core system components
  - `process_loan_data.py` - Dataset processor
  - `model_trainer.py` - Model training
  - `accountability_mapper.py` - Responsibility mapping
  - `dashboard.py` - Web interface
- `templates/` - HTML dashboard templates
- `models/` - Trained models and decision rules
- `logs/` - Audit trails

## Stakeholder Roles

The system maps decisions to four key stakeholders:

1. **Data Team Lead** - Data quality, bias in training data
2. **ML Engineer Lead** - Model architecture, fairness metrics
3. **System Operator** - Deployment, input validation
4. **Compliance Officer** - Regulatory compliance, audit oversight

## Technology Stack
- Python 3.x
- scikit-learn (Machine Learning)
- Flask (Web Framework)
- Pandas (Data Processing)
- HTML/CSS/JavaScript (Frontend)
