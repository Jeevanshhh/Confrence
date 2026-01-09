#!/usr/bin/env python3
"""
STEP-BY-STEP DEMO RUNNER
======================
Executes the entire Hardware-Aware AI Framework pipeline with detailed progress reporting.

This script:
1. Trains baseline model
2. Generates optimized TFLite models
3. Evaluates on all hardware profiles
4. Generates CSV report
5. Suggests visualization
"""

import os
import sys
import subprocess
from pathlib import Path

project_root = Path(__file__).parent

print("\n" + "="*70)
print("HARDWARE-AWARE AI FRAMEWORK - COMPLETE EXECUTION GUIDE")
print("="*70)

# Check Python version
print("\n[CHECK] Python Version")
print(f"  Python: {sys.version}")

# Check if dependencies are installed
print("\n[CHECK] Required Dependencies")
deps = ["tensorflow", "numpy", "pandas", "matplotlib"]
missing = []

for dep in deps:
    try:
        __import__(dep)
        print(f"  ✓ {dep}")
    except ImportError:
        print(f"  ✗ {dep} (NOT INSTALLED)")
        missing.append(dep)

if missing:
    print(f"\n[ERROR] Missing dependencies: {', '.join(missing)}")
    print("\nPlease install dependencies using:")
    print("  pip install -r requirements.txt")
    print("\nThen run this script again.")
    sys.exit(1)

print("\n✓ All dependencies found!")

# Step 1: Train baseline model
print("\n" + "-"*70)
print("STEP 1: TRAINING BASELINE MODEL")
print("-"*70)
baseline_model_path = project_root / "models" / "baseline" / "baseline_model"
if baseline_model_path.exists():
    print("\n✓ Baseline model already exists at:", baseline_model_path)
    use_existing = input("Use existing model? (y/n): ").lower() == 'y'
    if not use_existing:
        print("\nTraining new baseline model...")
        result = subprocess.run([sys.executable, "models/baseline/train_baseline.py"], 
                                cwd=project_root)
        if result.returncode != 0:
            print("✗ Baseline training failed!")
            sys.exit(1)
else:
    print("\nBaseline model not found. Training now...")
    print("This may take 2-5 minutes on CPU...")
    result = subprocess.run([sys.executable, "models/baseline/train_baseline.py"], 
                            cwd=project_root)
    if result.returncode != 0:
        print("✗ Baseline training failed!")
        sys.exit(1)

# Step 2: Run main pipeline
print("\n" + "-"*70)
print("STEP 2: RUNNING OPTIMIZATION & EVALUATION PIPELINE")
print("-"*70)
print("\nThis will:")
print("  • Generate optimized TFLite models")
print("  • Evaluate size and latency")
print("  • Test accuracy on hardware constraints")
print("  • Generate deployment_report.csv")

result = subprocess.run([sys.executable, "main.py"], cwd=project_root)
if result.returncode != 0:
    print("\n✗ Pipeline execution failed!")
    sys.exit(1)

# Check CSV was generated
csv_path = project_root / "reports" / "deployment_report.csv"
if not csv_path.exists():
    print("\n✗ deployment_report.csv was not generated!")
    sys.exit(1)

print("\n✓ Pipeline completed successfully!")

# Step 3: Display results
print("\n" + "-"*70)
print("STEP 3: DISPLAYING RESULTS")
print("-"*70)

try:
    import pandas as pd
    df = pd.read_csv(csv_path)
    print("\nDeployment Report Contents:")
    print(df.to_string(index=False))
except Exception as e:
    print(f"Could not display CSV: {e}")

# Step 4: Visualization
print("\n" + "-"*70)
print("STEP 4: VISUALIZATION")
print("-"*70)
print("\nTo view the accuracy vs model size plot, run:")
print("  python reports/visualize.py")

print("\n" + "="*70)
print("✓ FRAMEWORK EXECUTION COMPLETE!")
print("="*70)
print("\nNext Steps:")
print("  1. Review the CSV report: reports/deployment_report.csv")
print("  2. Run visualization: python reports/visualize.py")
print("  3. Check optimized models in: models/optimized/")
print("  4. Review documentation: README.md")
print("\n" + "="*70)
