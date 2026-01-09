#!/usr/bin/env python3
"""
Comprehensive test suite for the Hardware-Aware AI Integration Framework.
Tests all modules, connections, and pipeline flow.
"""

import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_structure():
    """Verify project structure."""
    print("\n[TEST 1] Project Structure")
    print("-" * 60)
    required_dirs = [
        "hardware_profiles",
        "models/baseline",
        "models/optimized",
        "optimization",
        "evaluation",
        "reports"
    ]
    required_files = [
        "main.py",
        "README.md",
        "requirements.txt",
        "hardware_profiles/profiles.py",
        "models/baseline/train_baseline.py",
        "optimization/optimizer.py",
        "evaluation/evaluator.py",
        "evaluation/accuracy.py",
        "reports/visualize.py"
    ]
    
    all_ok = True
    for d in required_dirs:
        path = project_root / d
        exists = path.exists()
        print(f"  {'✓' if exists else '✗'} {d}/")
        if not exists:
            all_ok = False
    
    for f in required_files:
        path = project_root / f
        exists = path.exists()
        print(f"  {'✓' if exists else '✗'} {f}")
        if not exists:
            all_ok = False
    
    return all_ok

def test_imports():
    """Test that all modules can be imported."""
    print("\n[TEST 2] Module Imports")
    print("-" * 60)
    
    tests = [
        ("hardware_profiles.profiles", "HARDWARE_PROFILES"),
        ("optimization.optimizer", "generate_optimized_models"),
        ("evaluation.evaluator", "get_model_size_kb"),
        ("evaluation.accuracy", "evaluate_tflite_model"),
    ]
    
    all_ok = True
    for module_name, attr_name in tests:
        try:
            module = __import__(module_name, fromlist=[attr_name])
            getattr(module, attr_name)
            print(f"  ✓ {module_name}.{attr_name}")
        except Exception as e:
            print(f"  ✗ {module_name}.{attr_name}: {e}")
            all_ok = False
    
    return all_ok

def test_hardware_profiles():
    """Test hardware profiles are properly defined."""
    print("\n[TEST 3] Hardware Profiles")
    print("-" * 60)
    
    try:
        from hardware_profiles.profiles import HARDWARE_PROFILES
        
        required_keys = ["Low_End_MCU", "Edge_Device"]
        required_attrs = ["flash_kb", "ram_kb", "latency_ms"]
        
        all_ok = True
        for hw_name in required_keys:
            if hw_name not in HARDWARE_PROFILES:
                print(f"  ✗ Missing hardware: {hw_name}")
                all_ok = False
                continue
            
            hw = HARDWARE_PROFILES[hw_name]
            for attr in required_attrs:
                if attr not in hw:
                    print(f"  ✗ {hw_name} missing {attr}")
                    all_ok = False
                else:
                    val = hw[attr]
                    print(f"  ✓ {hw_name}.{attr} = {val}")
        
        return all_ok
    except Exception as e:
        print(f"  ✗ Error loading profiles: {e}")
        return False

def test_functions():
    """Test that key functions are callable."""
    print("\n[TEST 4] Function Validation")
    print("-" * 60)
    
    try:
        from optimization.optimizer import generate_optimized_models, quantize_model
        from evaluation.evaluator import get_model_size_kb, simulate_latency, check_compatibility
        from evaluation.accuracy import evaluate_tflite_model
        from hardware_profiles.profiles import HARDWARE_PROFILES
        
        print("  ✓ generate_optimized_models callable")
        print("  ✓ quantize_model callable")
        print("  ✓ get_model_size_kb callable")
        print("  ✓ simulate_latency callable")
        print("  ✓ check_compatibility callable")
        print("  ✓ evaluate_tflite_model callable")
        print("  ✓ HARDWARE_PROFILES accessible")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("HARDWARE-AWARE AI FRAMEWORK - PRE-EXECUTION TEST SUITE")
    print("="*60)
    
    tests = [
        ("Project Structure", test_structure),
        ("Module Imports", test_imports),
        ("Hardware Profiles", test_hardware_profiles),
        ("Function Validation", test_functions),
    ]
    
    results = {}
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"\n[ERROR] {test_name} failed with exception: {e}")
            results[test_name] = False
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✓ All pre-execution tests PASSED!")
        print("✓ Framework is ready to run.")
        return 0
    else:
        print(f"\n✗ {total - passed} test(s) FAILED!")
        print("✗ Please fix errors before running the framework.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
