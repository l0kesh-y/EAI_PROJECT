"""
Audit Dashboard - Web interface for viewing accountability mappings
"""
from flask import Flask, render_template, jsonify, request
import json
import os
import pickle
import pandas as pd

# Set template folder to absolute path
template_dir = os.path.abspath('templates')
app = Flask(__name__, template_folder=template_dir)

def load_audit_log():
    """Load audit trail from file"""
    try:
        with open('logs/audit_trail.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def load_fairness_metrics():
    """Load fairness metrics"""
    try:
        with open('models/fairness_metrics.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def load_decision_rules():
    """Load decision rules"""
    try:
        with open('models/decision_rules.txt', 'r') as f:
            return f.read()
    except FileNotFoundError:
        return "Decision rules not available"

@app.route('/')
def index():
    """Landing page"""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/audit_log')
def get_audit_log():
    """API endpoint for audit log"""
    audit_log = load_audit_log()
    return jsonify(audit_log)

@app.route('/api/fairness_metrics')
def get_fairness_metrics():
    """API endpoint for fairness metrics"""
    metrics = load_fairness_metrics()
    return jsonify(metrics)

@app.route('/api/decision_rules')
def get_decision_rules():
    """API endpoint for decision rules"""
    rules = load_decision_rules()
    return jsonify({'rules': rules})

@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for making predictions"""
    try:
        # Load model
        with open('models/loan_model.pkl', 'rb') as f:
            model = pickle.load(f)
        
        # Get input data
        data = request.json
        application_data = [
            float(data['age']),
            float(data['income']),
            float(data['credit_score']),
            float(data['employment_years']),
            float(data['loan_amount']),
            float(data['debt_to_income_ratio'])
        ]
        
        # Make prediction
        prediction = model.predict([application_data])[0]
        prediction_proba = model.predict_proba([application_data])[0]
        
        result = {
            'prediction': 'Approved' if prediction == 1 else 'Denied',
            'confidence': float(max(prediction_proba)),
            'input_data': data
        }
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/statistics')
def get_statistics():
    """API endpoint for system statistics"""
    audit_log = load_audit_log()
    
    if not audit_log:
        return jsonify({
            'total_decisions': 0,
            'approval_rate': 0,
            'avg_confidence': 0,
            'high_severity_issues': 0
        })
    
    total = len(audit_log)
    approved = sum(1 for entry in audit_log if entry['decision'] == 'Approved')
    avg_confidence = sum(entry['confidence'] for entry in audit_log) / total
    
    high_severity = sum(1 for entry in audit_log 
                          for party in entry.get('accountable_parties', [])
                          if party.get('severity') == 'high')
    
    return jsonify({
        'total_decisions': total,
        'approval_rate': approved / total if total > 0 else 0,
        'avg_confidence': avg_confidence,
        'high_severity_issues': high_severity
    })

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('logs', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    
    print("=" * 60)
    print("AI Accountability Dashboard")
    print("=" * 60)
    print("\nStarting Flask server...")
    print("Dashboard will be available at: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)