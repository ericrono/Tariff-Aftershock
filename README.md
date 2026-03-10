# 📊 Yale Budget Lab Tariff Analysis

> **Comprehensive econometric analysis of U.S. tariff impacts following the SCOTUS ruling**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-Educational-green.svg)]()
[![Status](https://img.shields.io/badge/Status-Complete-success.svg)]()

## 🎯 Project Overview

This data science project analyzes the economic and fiscal effects of U.S. tariff policies based on the Yale Budget Lab's "State of U.S. Tariffs: February 20, 2026 Update" report. Using advanced statistical methods and machine learning, we quantify impacts across multiple dimensions:

- 💰 **$927B Revenue** over 10 years (dynamic scoring)
- 🏭 **16 Economic Sectors** analyzed for GDP impacts
- 🌍 **7 Countries/Regions** international spillover effects
- 📈 **ML Forecasting** to 2040 using linear regression
- 📊 **8 Visualizations** publication-quality charts

## 📁 Project Structure

```
tariff-analysis/
│
├── 📓 notebooks/                    # Jupyter notebooks
│   ├── tariff_analysis.ipynb       # Standard analysis notebook
│   └── tariff_analysis_enhanced.ipynb  # Enhanced with vivid descriptions
│
├── 📜 scripts/                      # Python scripts
│   ├── tariff_analysis.py          # Main analysis script
│   ├── tariff_analysis_notebook.py # Notebook-style script
│   ├── test_environment.py         # Environment checker
│   └── generate_enhanced_notebook.py  # Notebook generator
│
├── 📊 outputs/                      # Generated outputs
│   ├── visualizations/             # PNG charts (8 files)
│   │   ├── fig1_historical_tariffs.png
│   │   ├── fig2_revenue_projections.png
│   │   ├── fig3_sectoral_gdp.png
│   │   ├── fig4_regional_tariffs.png
│   │   ├── fig5_commodity_prices.png
│   │   ├── fig6_country_gdp.png
│   │   ├── fig7_revenue_components.png
│   │   └── fig8_price_correlation.png
│   │
│   └── data/                       # CSV exports (7 files)
│       ├── output_summary_metrics.csv
│       ├── output_regional_tariffs.csv
│       ├── output_revenue_projections.csv
│       ├── output_sectoral_gdp.csv
│       ├── output_country_gdp.csv
│       ├── output_commodity_prices.csv
│       └── output_revenue_forecast.csv
│
├── 📚 docs/                         # Documentation
│   ├── README.md                   # This file
│   ├── QUICKSTART.md               # Quick start guide
│   ├── PROJECT_SUMMARY.md          # Project overview
│   ├── STRUCTURE.md                # Detailed structure
│   ├── INDEX.md                    # File index
│   ├── extensions.md               # Advanced features
│   └── COMPLETION_STATUS.md        # Project status
│
├── 📁 data/                         # Source data
│   └── TBL-Data-February-Tariffs-202602_0.xlsx
│
├── requirements.txt                 # Python dependencies
├── run_analysis.bat                 # Windows runner
└── run_analysis.sh                  # Unix/Mac runner

```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

```bash
# Clone or download the project
cd tariff-analysis

# Install dependencies
pip install -r requirements.txt
```

### Running the Analysis

#### Option 1: Jupyter Notebook (Recommended)

```bash
# Launch Jupyter
jupyter notebook

# Open either:
# - notebooks/tariff_analysis.ipynb (standard)
# - notebooks/tariff_analysis_enhanced.ipynb (with rich descriptions)
```

#### Option 2: Python Script

```bash
# Run complete analysis
python scripts/tariff_analysis.py

# This generates:
# - 8 PNG visualizations in outputs/visualizations/
# - 7 CSV files in outputs/data/
# - Console output with key findings
```

#### Option 3: Quick Run Scripts

**Windows:**
```cmd
run_analysis.bat
```

**Unix/Mac:**
```bash
chmod +x run_analysis.sh
./run_analysis.sh
```

## 📊 Key Findings

### Tariff Rates
- **Overall Rate**: 8.0% (post-substitution), up from 2.42% historical
- **Highest Regional Rate**: Mexico (9.2%)
- **Substitution Effect**: ~1.1 pp reduction on average

### Revenue Projections
- **10-Year Total**: $927B (dynamic scoring)
- **Annual Average**: $92.7B
- **2036 Forecast**: $154.2B
- **Growth Rate**: $11.2B per year

### Economic Impact
- **GDP Decline**: -0.1% long-run
- **Household Loss**: $618 per family
- **Unemployment**: +0.3 percentage points

### Sectoral Winners & Losers
- **Biggest Winner**: Durable Goods Manufacturing (+2.6%)
- **Biggest Loser**: Agriculture (-1.4%)

### Commodity Prices
- **Most Affected**: Metal products (+19.3% short-run)
- **Price Correlation**: r=0.9999 (short vs long-run)

### International Impact
- **USA**: -0.10% GDP
- **China**: -0.14% GDP
- **Winners**: EU, Japan, ROW (slight positive spillovers)

## 📈 Visualizations

The project generates 8 publication-quality visualizations:

1. **Historical Tariff Rates** - Trend from 2015-2025
2. **Revenue Projections** - Forecast to 2040 with ML model
3. **Sectoral GDP Changes** - Winners and losers by industry
4. **Regional Tariff Comparison** - Geographic distribution
5. **Commodity Price Effects** - Short-run vs long-run
6. **International GDP Impacts** - Global spillovers
7. **Revenue Components** - Conventional vs dynamic scoring
8. **Price Correlation** - Scatter plot with regression line

All charts are saved at 300 DPI for publication quality.

## 🔬 Methodology

### Data Sources
- **Yale Budget Lab**: "State of U.S. Tariffs: February 20, 2026 Update"
- **7 Datasets**: Summary metrics, regional rates, historical trends, revenue projections, sectoral GDP, country impacts, commodity prices

### Statistical Methods
- **Descriptive Statistics**: Mean, median, range, correlations
- **Linear Regression**: Revenue forecasting with R²=0.71
- **Correlation Analysis**: Price effects, tariff rates
- **Dynamic Scoring**: Behavioral adjustments included

### Tools & Libraries
- **pandas**: Data manipulation
- **numpy**: Numerical computing
- **matplotlib**: Visualization
- **scikit-learn**: Machine learning

## 📚 Documentation

- **[QUICKSTART.md](docs/QUICKSTART.md)**: Get started in 5 minutes
- **[PROJECT_SUMMARY.md](docs/PROJECT_SUMMARY.md)**: Comprehensive overview
- **[extensions.md](docs/extensions.md)**: Advanced features and enhancements
- **[STRUCTURE.md](docs/STRUCTURE.md)**: Detailed file structure

## 🎓 Use Cases

### Academic Research
- Cite Yale Budget Lab as source
- Use visualizations in papers/presentations
- Extend analysis with additional scenarios

### Policy Analysis
- Compare Current Policy vs IEEPA scenarios
- Analyze distributional effects
- Forecast long-term revenue impacts

### Business Intelligence
- Assess sector-specific impacts
- Evaluate commodity price risks
- Plan for international trade shifts

### Educational
- Learn data science workflow
- Practice regression modeling
- Study economic policy analysis

## 🔧 Customization

### Change Forecast Horizon

```python
# In scripts/tariff_analysis.py, modify:
future_years = np.arange(2026, 2051).reshape(-1, 1)  # Extend to 2050
```

### Add New Scenario

```python
df_revenue['My_Scenario'] = [values...]
plt.plot(df_revenue['Year'], df_revenue['My_Scenario'])
```

### Export to Excel

```python
with pd.ExcelWriter('results.xlsx') as writer:
    df_revenue.to_excel(writer, sheet_name='Revenue')
    df_sector.to_excel(writer, sheet_name='Sectors')
```

## 🐛 Troubleshooting

### Import Errors

```bash
pip install pandas numpy scikit-learn matplotlib
```

### Visualization Issues

```python
# Add at top of script
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
```

### Test Environment

```bash
python scripts/test_environment.py
```

## 📝 License

This analysis is for educational and research purposes. When using:
- Cite Yale Budget Lab as the data source
- Acknowledge this analysis framework if adapted
- Share modifications with the community

## 🙏 Acknowledgments

- **Yale Budget Lab** for comprehensive tariff analysis
- **Python Data Science Community** for excellent tools
- **Contributors** to pandas, numpy, matplotlib, scikit-learn

## 📧 Contact

For questions, issues, or contributions, please refer to the project documentation.

---

**Last Updated**: February 26, 2026  
**Status**: ✅ Complete  
**Version**: 1.0.0
