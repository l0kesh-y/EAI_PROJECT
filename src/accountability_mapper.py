"""
Accountability Mapper - Maps AI decisions to responsible stakeholders
"""
import pandas as pd
import numpy as np
import pickle
import json
from datetime import datetime
import os

class StakeholderDatabase:
    """Database of stakeholders and their responsibilities"""
    
    def __init__(self):
        self.stakeholders = {
            'data_provider': {
                'name': 'Data Team Lead',
                'email': 'data.lead@company.com',
                'responsibilities': ['Data quality', 'Bias in training data', 'Feature engineering']
            },
            'lead_developer': {
                'name': 'ML Engineer Lead',
                'email': 'ml.lead@company.com',
                'responsibilities': ['Model architecture', 'Algorithm selection', 'Fairness metrics']
            },
            'operator': {
                'name': 'System Operator',
                'email': 'ops@company.com',
                'responsibilities': ['Deployment', 'Input validation', 'System usage']
            },
            'compliance_officer': {
                'name': 'Compliance Officer',
                'email': 'compliance@company.com',
                'responsibilities': ['Regulatory compliance', 'Audit oversight', 'Policy enforcement']
            }
        }
    
    def get_stakeholder(self, role):
        """Get stakeholder information by role"""
        return self.stakeholders.get(role, {})

class AccountabilityMapper:
    """Maps AI decisions to accountable parties"""
    
    def __init__(self, model_path='models/loan_model.pkl'):
        with open(model_path, 'rb') as f:
            self.model = pickle.load(f)
        self.stakeholder_db = StakeholderDatabase()
        self.audit_log = []
        
    def predict_with_explanation(self, application_data):
        """Make prediction and provide explanation"""
        # Get prediction
        prediction = self.model.predict([application_data])[0]
        prediction_proba = self.model.predict_proba([application_data])[0]
        
        # Get decision path
        decision_path = self.model.decision_path([application_data])
        feature_names = ['age', 'income', 'credit_score', 'employment_years', 
                        'loan_amount', 'debt_to_income_ratio']
        
        # Extract feature importance for this decision
        feature_importance = self.model.feature_importances_
        
        explanation = {
            'prediction': 'Approved' if prediction == 1 else 'Denied',
            'confidence': float(max(prediction_proba)),
            'key_factors': dict(zip(feature_names, application_data)),
            'feature_importance': dict(zip(feature_names, feature_importance))
        }
        
        return prediction, explanation
    
    def map_responsibility(self, application_data, prediction, explanation):
        """Map decision to responsible stakeholders"""
        responsibilities = []
        
        # Check data quality issues
        if application_data[1] < 20000:  # Low income
            responsibilities.append({
                'stakeholder': 'data_provider',
                'reason': 'Low income data point - verify data quality and collection process',
                'severity': 'medium'
            })
        
        if application_data[2] < 500:  # Very low credit score
            responsibilities.append({
                'stakeholder': 'data_provider',
                'reason': 'Unusually low credit score - validate data source',
                'severity': 'high'
            })
        
        # Check model logic issues
        if explanation['confidence'] < 0.6:
            responsibilities.append({
                'stakeholder': 'lead_developer',
                'reason': 'Low confidence prediction - model may need retraining',
                'severity': 'medium'
            })
        
        # Check for potential bias
        top_feature = max(explanation['feature_importance'].items(), key=lambda x: x[1])[0]
        if top_feature in ['age'] and explanation['feature_importance'][top_feature] > 0.3:
            responsibilities.append({
                'stakeholder': 'lead_developer',
                'reason': f'High reliance on {top_feature} - potential age discrimination',
                'severity': 'high'
            })
        
        # Check operational issues
        if application_data[4] > 80000:  # Very high loan amount
            responsibilities.append({
                'stakeholder': 'operator',
                'reason': 'High-risk loan amount - requires manual review',
                'severity': 'medium'
            })
        
        # Always include compliance officer for denied applications
        if prediction == 0:
            responsibilities.append({
                'stakeholder': 'compliance_officer',
                'reason': 'Loan denial - ensure regulatory compliance and fair lending practices',
                'severity': 'low'
            })
        
        return responsibilities
    
    def create_audit_trail(self, application_id, application_data, prediction, 
                          explanation, responsibilities):
        """Create detailed audit trail"""
        audit_entry = {
            'timestamp': datetime.now().isoformat(),
            'application_id': application_id,
            'input_data': {
                'age': application_data[0],
                'income': application_data[1],
                'credit_score': application_data[2],
                'employment_years': application_data[3],
                'loan_amount': application_data[4],
                'debt_to_income_ratio': application_data[5]
            },
            'decision': explanation['prediction'],
            'confidence': explanation['confidence'],
            'explanation': explanation,
            'accountable_parties': []
        }
        
        # Add stakeholder details
        for resp in responsibilities:
            stakeholder_info = self.stakeholder_db.get_stakeholder(resp['stakeholder'])
            audit_entry['accountable_parties'].append({
                'role': resp['stakeholder'],
                'name': stakeholder_info.get('name', 'Unknown'),
                'email': stakeholder_info.get('email', 'Unknown'),
                'reason': resp['reason'],
                'severity': resp['severity']
            })
        
        self.audit_log.append(audit_entry)
        return audit_entry
    
    def save_audit_log(self, path='logs/audit_trail.json'):
        """Save audit log to file"""
        os.makedirs('logs', exist_ok=True)
        with open(path, 'w') as f:
            json.dump(self.audit_log, f, indent=2)
        print(f"✓ Audit log saved to {path}")

def run_sample_audits():
    """Run sample applications through the accountability system"""
    mapper = AccountabilityMapper()
    
    # Sample applications
    test_cases = [
        {
            'id': 'APP001',
            'data': [25, 28000, 580, 2, 35000, 0.45],
            'description': 'Young applicant, low income, low credit score'
        },
        {
            'id': 'APP002', 
            'data': [45, 75000, 720, 15, 50000, 0.25],
            'description': 'Middle-aged, good income, good credit'
        },
        {
            'id': 'APP003',
            'data': [35, 55000, 650, 8, 85000, 0.35],
            'description': 'High loan amount request'
        }
    ]
    
    print("\n=== Running Accountability Audits ===\n")
    
    for case in test_cases:
        print(f"\n--- {case['id']}: {case['description']} ---")
        
        # Make prediction
        prediction, explanation = mapper.predict_with_explanation(case['data'])
        
        print(f"Decision: {explanation['prediction']}")
        print(f"Confidence: {explanation['confidence']:.2%}")
        
        # Map responsibilities
        responsibilities = mapper.map_responsibility(case['data'], prediction, explanation)
        
        print(f"\nAccountable Parties ({len(responsibilities)}):")
        for resp in responsibilities:
            stakeholder = mapper.stakeholder_db.get_stakeholder(resp['stakeholder'])
            print(f"  • {stakeholder['name']} ({resp['stakeholder']})")
            print(f"    Reason: {resp['reason']}")
            print(f"    Severity: {resp['severity'].upper()}")
        
        # Create audit trail
        audit_entry = mapper.create_audit_trail(
            case['id'], case['data'], prediction, explanation, responsibilities
        )
    
    # Save audit log
    mapper.save_audit_log()
    
    print("\n✓ Accountability mapping complete!")
    return mapper

if __name__ == "__main__":
    run_sample_audits()
