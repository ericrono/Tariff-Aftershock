"""
Environment Test Script
Run this to verify all dependencies are installed correctly
"""

import sys

print("="*80)
print("TESTING ENVIRONMENT FOR TARIFF ANALYSIS PROJECT")
print("="*80)

# Test Python version
print(f"\nPython Version: {sys.version}")
if sys.version_info < (3, 7):
    print("❌ ERROR: Python 3.7+ required")
    sys.exit(1)
else:
    print("✓ Python version OK")

# Test required packages
required_packages = {
    'pandas': 'Data manipulation',
    'numpy': 'Numerical computing',
    'sklearn': 'Machine learning (scikit-learn)',
    'matplotlib': 'Visualization'
}

print("\n" + "-"*80)
print("CHECKING REQUIRED PACKAGES")
print("-"*80)

all_installed = True
for package, description in required_packages.items():
    try:
        if package == 'sklearn':
            import sklearn
            version = sklearn.__version__
        else:
            module = __import__(package)
            version = module.__version__
        print(f"✓ {package:15} v{version:10} - {description}")
    except ImportError:
        print(f"❌ {package:15} NOT FOUND - {description}")
        all_installed = False

# Test optional packages
optional_packages = {
    'plotly': 'Interactive visualizations',
    'statsmodels': 'Advanced time-series',
    'streamlit': 'Web dashboards',
    'networkx': 'Network analysis',
    'openpyxl': 'Excel export'
}

print("\n" + "-"*80)
print("CHECKING OPTIONAL PACKAGES (for extensions)")
print("-"*80)

for package, description in optional_packages.items():
    try:
        module = __import__(package)
        version = module.__version__
        print(f"✓ {package:15} v{version:10} - {description}")
    except ImportError:
        print(f"○ {package:15} not installed - {description}")

# Test basic functionality
print("\n" + "-"*80)
print("TESTING BASIC FUNCTIONALITY")
print("-"*80)

try:
    import pandas as pd
    import numpy as np
    from sklearn.linear_model import LinearRegression
    import matplotlib.pyplot as plt
    
    # Create test data
    df = pd.DataFrame({'x': [1, 2, 3], 'y': [2, 4, 6]})
    
    # Test regression
    model = LinearRegression()
    X = df['x'].values.reshape(-1, 1)
    y = df['y'].values
    model.fit(X, y)
    
    # Test plotting (without display)
    plt.figure()
    plt.plot(df['x'], df['y'])
    plt.close()
    
    print("✓ Data manipulation (pandas)")
    print("✓ Numerical operations (numpy)")
    print("✓ Linear regression (scikit-learn)")
    print("✓ Plotting (matplotlib)")
    
except Exception as e:
    print(f"❌ Functionality test failed: {e}")
    all_installed = False

# Final verdict
print("\n" + "="*80)
if all_installed:
    print("✓ ENVIRONMENT READY")
    print("="*80)
    print("\nYou can now run:")
    print("  python tariff_analysis.py")
    print("  python tariff_analysis_notebook.py")
else:
    print("❌ ENVIRONMENT NOT READY")
    print("="*80)
    print("\nInstall missing packages:")
    print("  pip install pandas numpy scikit-learn matplotlib")
    print("\nOr use requirements file:")
    print("  pip install -r requirements.txt")

print()
