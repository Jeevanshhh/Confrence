import tensorflow as tf
import pandas as pd
import os

from hardware_profiles.profiles import HARDWARE_PROFILES
from optimization.optimizer import generate_optimized_models
from evaluation.evaluator import get_model_size_kb, simulate_latency, check_compatibility
from evaluation.accuracy import evaluate_tflite_model

# Ensure working from project root
# Load test data
(_, _), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_test = x_test.reshape(-1, 28, 28, 1).astype('float32') / 255.0

BASELINE_MODEL = os.path.join("models", "baseline", "baseline_model")

print("\n" + "="*60)
print("HARDWARE-AWARE AI INTEGRATION & OPTIMIZATION FRAMEWORK")
print("="*60 + "\n")

# Create output directories
os.makedirs("models/optimized", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# Step 1: Generate optimized models
print("[1/4] Generating optimized TFLite models...")
try:
    optimized_models = generate_optimized_models(BASELINE_MODEL)
    print(f"✓ Generated {len(optimized_models)} optimized model(s)\n")
except Exception as e:
    print(f"✗ Error during model optimization: {e}")
    raise

results = []

# Step 2: Evaluate models
print("[2/4] Evaluating models on hardware constraints...")
for model_name, model_path in optimized_models.items():
    print(f"\n  Evaluating: {model_name}")
    size_kb = get_model_size_kb(model_path)
    print(f"    - Size: {size_kb:.2f} KB")
    
    latency_ms = simulate_latency(model_path)
    print(f"    - Latency: {latency_ms:.2f} ms")
    
    accuracy = evaluate_tflite_model(model_path, x_test[:500], y_test[:500]) * 100.0
    print(f"    - Accuracy: {accuracy:.2f}%")

    for hw_name, hw in HARDWARE_PROFILES.items():
        deployable = check_compatibility(size_kb, latency_ms, hw)
        status = "✓ DEPLOYABLE" if deployable else "✗ NOT DEPLOYABLE"
        print(f"    - {hw_name}: {status}")

        results.append({
            "Model": model_name,
            "Hardware": hw_name,
            "Size (KB)": round(size_kb, 2),
            "Latency (ms)": round(latency_ms, 2),
            "Accuracy (%)": round(accuracy, 2),
            "Deployable": deployable
        })

# Step 3: Generate CSV report
print("\n[3/4] Generating deployment report...")
df = pd.DataFrame(results)
print("\nDeployment Evaluation Results:")
print("-" * 70)
print(df.to_string(index=False))
print("-" * 70)

csv_path = os.path.join("reports", "deployment_report.csv")
df.to_csv(csv_path, index=False)
print(f"✓ Report saved to {csv_path}\n")

# Step 4: Summary
print("[4/4] Summary:")
deployable_count = df['Deployable'].sum()
total_count = len(df)
print(f"✓ {deployable_count}/{total_count} configurations are deployable")
print("\n" + "="*60)
print("FRAMEWORK EXECUTION COMPLETE")
print("="*60)
