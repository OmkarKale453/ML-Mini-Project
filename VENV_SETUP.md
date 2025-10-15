# Quick Start Guide - Virtual Environment Setup

## ✅ Virtual Environment is Already Set Up!

All required packages are now installed in a local virtual environment.

## How to Use

### Option 1: Use Batch Scripts (Windows - Easiest)

Just double-click these files:

- **`train.bat`** - Train the model on the full dataset
- **`test.bat`** - Run tests on the trained model
- **`run.bat`** - Run any Python command (e.g., `run.bat main.py --help`)

### Option 2: Manual Commands (Any Terminal)

**On Windows (Command Prompt or PowerShell):**

```bash
# Activate virtual environment
venv\Scripts\activate

# Now use 'python' normally
python main.py --mode train --data-dir data/authors_dataset_expanded
python test_model.py
```

**On Windows (Git Bash):**

```bash
# Activate virtual environment
source venv/Scripts/activate

# Now use 'python' normally
python main.py --mode train --data-dir data/authors_dataset_expanded
python test_model.py
```

**On Linux/Mac:**

```bash
# Activate virtual environment
source venv/bin/activate

# Now use 'python' normally
python main.py --mode train --data-dir data/authors_dataset_expanded
python test_model.py
```

### Option 3: Without Activating (Quick One-off Commands)

**Windows:**

```bash
venv\Scripts\python.exe main.py --mode train --data-dir data/authors_dataset_expanded
```

**Linux/Mac:**

```bash
venv/bin/python main.py --mode train --data-dir data/authors_dataset_expanded
```

## Common Commands

### Train the Model

```bash
# Activate venv first, then:
python main.py --mode train --data-dir data/authors_dataset_expanded

# Compare all 4 models
python main.py --mode train --data-dir data/authors_dataset_expanded --compare
```

### Make Predictions

```bash
# Activate venv first, then:
python main.py --mode predict --text "Your text here"
```

### Run Tests

```bash
# Activate venv first, then:
python test_model.py
```

### Demo Mode

```bash
# Activate venv first, then:
python main.py --mode demo
```

## Installed Packages

- numpy
- pandas
- scikit-learn
- nltk
- matplotlib
- seaborn
- joblib
- scipy

## Troubleshooting

**Issue:** "ModuleNotFoundError: No module named 'sklearn'"

**Solution:** Make sure you activated the virtual environment first:

```bash
# Windows (Git Bash)
source venv/Scripts/activate

# Windows (Command Prompt)
venv\Scripts\activate

# Then run your Python command
python main.py
```

## Deactivating the Virtual Environment

When you're done working:

```bash
deactivate
```

---

**Note:** The virtual environment is stored in the `venv/` directory and is already added to `.gitignore`.
