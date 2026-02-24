# 🚀 Deployment Guide

## Push to GitHub

### Step 1: Initialize Git Repository

```bash
git init
git add .
git commit -m "Initial commit: AI Accountability Dashboard with Vercel-style UI"
```

### Step 2: Create GitHub Repository

1. Go to https://github.com/new
2. Create a new repository named `ai-accountability-dashboard`
3. Don't initialize with README (we already have one)

### Step 3: Push to GitHub

```bash
git remote add origin https://github.com/YOUR_USERNAME/ai-accountability-dashboard.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Alternative: Using GitHub CLI

If you have GitHub CLI installed:

```bash
gh repo create ai-accountability-dashboard --public --source=. --remote=origin
git push -u origin main
```

## What Gets Pushed

### Included Files
✓ Source code (src/)
✓ Templates (templates/)
✓ Documentation (*.md files)
✓ Configuration (requirements.txt)
✓ Helper scripts (*.py)
✓ Directory structure (.gitkeep files)

### Excluded Files (via .gitignore)
✗ Generated models (*.pkl)
✗ Data files (*.csv)
✗ Log files (*.json)
✗ Python cache (__pycache__)
✗ Virtual environments (venv/)
✗ IDE settings (.vscode/)

## Repository Structure

```
ai-accountability-dashboard/
├── .gitignore
├── README.md
├── requirements.txt
├── QUICKSTART.md
├── DEPLOYMENT.md
├── NEW_UI_GUIDE.md
├── src/
│   ├── dashboard.py
│   ├── model_trainer.py
│   ├── accountability_mapper.py
│   ├── data_generator.py
│   └── process_loan_data.py
├── templates/
│   ├── index.html
│   └── dashboard.html
├── data/
│   └── .gitkeep
├── logs/
│   └── .gitkeep
├── models/
│   └── .gitkeep
└── [helper scripts]
```

## Clone and Setup (For Others)

When someone clones your repository:

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/ai-accountability-dashboard.git
cd ai-accountability-dashboard

# Install dependencies
pip install -r requirements.txt

# Generate dataset
python create_dataset.py

# Run the system
python run_system.py

# Open browser to http://localhost:5000
```

## Deploy to Cloud

### Option 1: Heroku

1. Create `Procfile`:
```
web: python src/dashboard.py
```

2. Deploy:
```bash
heroku create ai-accountability-dashboard
git push heroku main
```

### Option 2: Railway

1. Connect your GitHub repository
2. Railway auto-detects Python
3. Set start command: `python src/dashboard.py`

### Option 3: Render

1. Connect GitHub repository
2. Set build command: `pip install -r requirements.txt`
3. Set start command: `python src/dashboard.py`

### Option 4: Google Cloud Run

```bash
# Build container
gcloud builds submit --tag gcr.io/PROJECT_ID/ai-dashboard

# Deploy
gcloud run deploy --image gcr.io/PROJECT_ID/ai-dashboard --platform managed
```

## Environment Variables

For production deployment, set these:

```bash
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
PORT=5000
```

## Production Considerations

### 1. Use Production Server
Replace Flask development server with Gunicorn:

```bash
pip install gunicorn
gunicorn src.dashboard:app
```

### 2. Enable HTTPS
Use a reverse proxy (nginx) or cloud provider SSL

### 3. Database
Consider moving from JSON files to PostgreSQL/MongoDB

### 4. Authentication
Add user authentication for production use

### 5. Rate Limiting
Implement API rate limiting

### 6. Monitoring
Add logging and error tracking (Sentry, etc.)

## GitHub Repository Settings

### Recommended Settings

1. **Description**: "AI Accountability Dashboard - Transparent loan decision system with full audit trail"

2. **Topics**: 
   - ai
   - machine-learning
   - accountability
   - transparency
   - flask
   - dashboard
   - loan-approval
   - fairness
   - audit-trail

3. **Website**: Your deployed URL (if applicable)

4. **License**: MIT (or your choice)

### Branch Protection

For collaborative work:
- Require pull request reviews
- Require status checks
- Require branches to be up to date

## Continuous Integration

### GitHub Actions Workflow

Create `.github/workflows/test.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: python -m pytest
```

## Collaboration

### Contributing Guidelines

Create `CONTRIBUTING.md`:

```markdown
# Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Code Style
- Follow PEP 8
- Use meaningful variable names
- Add comments for complex logic
- Update documentation
```

## License

Add `LICENSE` file (MIT example):

```
MIT License

Copyright (c) 2024 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy...
```

## Quick Commands Reference

```bash
# Initialize and push
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/REPO.git
git push -u origin main

# Update after changes
git add .
git commit -m "Description of changes"
git push

# Create new branch
git checkout -b feature-name
git push -u origin feature-name

# Pull latest changes
git pull origin main

# View status
git status

# View commit history
git log --oneline
```

## Troubleshooting

### Large Files
If you accidentally committed large files:
```bash
git rm --cached path/to/large/file
git commit -m "Remove large file"
```

### Reset to Previous Commit
```bash
git reset --hard HEAD~1
```

### Undo Last Commit (Keep Changes)
```bash
git reset --soft HEAD~1
```

## Next Steps

1. ✅ Push to GitHub
2. ✅ Add repository description and topics
3. ✅ Create a nice README with screenshots
4. ✅ Add a LICENSE file
5. ✅ Consider deploying to cloud
6. ✅ Share with others!

## Support

For issues or questions:
- Open a GitHub issue
- Check existing documentation
- Review the code comments

Happy deploying! 🚀
