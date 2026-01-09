# AI_Hardware_Framework

Hardware-aware AI integration and optimization framework (MVP).

Overview
- Train baseline CNN on MNIST (too large for low-end MCU)
- Convert baseline to INT8 TFLite
- Evaluate size, simulated latency, and accuracy
- Produce a CSV report and visualization

Quick start
1. Create and activate a Python virtual env (recommended Python 3.10):

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install deps:

```powershell
pip install -r requirements.txt
```

3. Train baseline model (creates `models/baseline/baseline_model`):

```powershell
python models/baseline/train_baseline.py
```

4. Run the pipeline (generates optimized tflite, CSV report):

```powershell
python main.py
```

5. Visualize results:

```powershell
python reports/visualize.py
```

Notes
- INT8 quantization uses a small representative dataset from MNIST test split.
- All paths are relative; run commands from the project root `AI_Hardware_Framework`.
- If TensorFlow install is large on your machine, consider using a CPU-only wheel compatible with your Python version.
