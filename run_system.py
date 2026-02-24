"""
Complete System Runner - Processes data, trains model, and launches dashboard
"""
import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and display status"""
    print(f"\n{'='*60}")
    print(f"Step: {description}")
    print(f"{'='*60}")
    
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(result.stdout)
        print(f"✓ {description} completed successfully")
        return True
    else:
        print(f"✗ Error in {description}")
        print(result.stderr)
        return False

def main():
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║     AI Accountability Mapping System - Setup & Run         ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    # Check if data exists
    if not os.path.exists('data/loan_applications.csv'):
        print("\n1. Processing loan dataset...")
        if not run_command('python src/process_loan_data.py', 'Data Processing'):
            print("\n⚠️  Data processing failed. Using data generator instead...")
            run_command('python src/data_generator.py', 'Data Generation')
    else:
        print("\n✓ Dataset already exists")
    
    # Train model
    print("\n2. Training model...")
    if not run_command('python src/model_trainer.py', 'Model Training'):
        print("\n✗ Model training failed. Please check the error above.")
        return
    
    # Run accountability mapping
    print("\n3. Running accountability audit...")
    if not run_command('python src/accountability_mapper.py', 'Accountability Mapping'):
        print("\n⚠️  Accountability mapping had issues, but continuing...")
    
    # Launch dashboard
    print("\n4. Launching dashboard...")
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║                  Dashboard Starting                        ║
    ║                                                            ║
    ║  Open your browser and navigate to:                       ║
    ║  http://localhost:5000                                     ║
    ║                                                            ║
    ║  Press Ctrl+C to stop the server                          ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    subprocess.run('python src/dashboard.py', shell=True)

if __name__ == "__main__":
    main()
