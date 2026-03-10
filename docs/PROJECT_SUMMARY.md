# Yale Budget Lab Tariff Analysis - Project Summary

## Overview

This is a complete data science project analyzing U.S. tariff impacts based on the Yale Budget Lab's February 2026 report. The project includes data loading, statistical analysis, machine learning forecasting, and professional visualizations.

## What's Included

### Core Analysis Files
- `tariff_analysis.py` - Main automated analysis script (recommended)
- `tariff_analysis_notebook.py` - Jupyter-style version with cell boundaries
- `test_environment.py` - Verify your Python environment

### Documentation
- `README.md` - Comprehensive project documentation
- `QUICKSTART.md` - Get started in 5 minutes
- `extensions.md` - Advanced features and enhancements
- `requirements.txt` - Python dependencies
- `PROJECT_SUMMARY.md` - This file

### Data Sources (embedded in code)
All data from Yale Budget Lab report:
- Table 1: Summary Economic & Fiscal Effects
- Table 2: Regional Tariff Rates
- Table 3: Revenue Projections (2026-2035)
- Figure 1: Historical Tariff Rates (2015-2025)
- Figure 3: Sectoral GDP Changes
- Figure 4: Country GDP Impacts
- Figure 6: Commodity Price Effects

## Key Features

### 1. Data Analysis
- Summary statistics for all datasets
- Correlation analysis (price effects, tariff rates)
- Identification of winners/losers by sector
- Cumulative revenue calculations
- Growth rate analysis

### 2. Machine Learning
- Linear regression model for revenue forecasting
- Forecast extends to 2036 and beyond
- Model evaluation (R², RMSE)
- Prediction intervals

### 3. Visualizations (8 publication-quality charts)
1. Historical tariff rates trend
2. Revenue projections with forecast
3. Sectoral GDP impacts (horizontal bar)
4. Regional tariff comparisons (grouped bar)
5. Commodity price effects (grouped bar)
6. International GDP impacts (bar chart)
7. Revenue components breakdown (area chart)
8. Price correlation scatter plot

### 4. Data Exports
All results exported to CSV for further analysis in Excel, R, or other tools.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Test environment
python test_environment.py

# 3. Run analysis
python tariff_analysis.py
```

**That's it!** You'll get 8 PNG files and 7 CSV files with complete analysis.

## Key Findings

### Economic Impact
- **Tariff Rate**: 8.0% (up from 2.42% historical)
- **GDP Impact**: -0.1% long-run decline
- **Household Cost**: $618 average income loss
- **Unemployment**: +0.3 percentage points

### Revenue
- **10-Year Total**: $927B (dynamic scoring)
- **Annual Average**: $92.7B
- **2036 Forecast**: $130.7B
- **Growth Rate**: $6.6B per year

### Sectoral Winners
1. Durable Goods Manufacturing: +2.6%
2. Total Manufacturing: +1.2%

### Sectoral Losers
1. Agriculture: -1.4%
2. Mining: -1.1%
3. Non-Durable Goods: -0.8%

### Most Affected Commodities
1. Metal products: +19.3% (short-run)
2. Metals nec: +18.1%
3. Motor vehicles: +15.3%

### International Impact
- USA: -0.10%
- China: -0.14%
- Canada: -0.08%
- Mexico: -0.12%
- EU, Japan, ROW: Slight positive spillovers

## Technical Details

### Libraries Used
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computations
- **scikit-learn**: Linear regression modeling
- **matplotlib**: Publication-quality visualizations

### Analysis Sections
1. Data Loading (7 datasets)
2. Summary Statistics
3. Correlation Analysis
4. Linear Regression Forecasting
5. Visualizations (8 charts)
6. Advanced Analysis (cumulative impacts)
7. Data Export (CSV files)
8. Key Findings Summary

### Code Quality
- Well-commented and documented
- Modular structure with clear sections
- Error handling and warnings suppressed
- Professional visualization styling
- Reproducible results

## Use Cases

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

## Customization Examples

### Change Forecast Horizon
```python
future_years = np.arange(2026, 2051).reshape(-1, 1)  # Extend to 2050
```

### Add New Scenario
```python
df_revenue['My_Scenario'] = [values...]
plt.plot(df_revenue['Year'], df_revenue['My_Scenario'])
```

### Filter Analysis Period
```python
df_subset = df_revenue[df_revenue['Year'].between(2030, 2035)]
```

### Export to Excel
```python
with pd.ExcelWriter('results.xlsx') as writer:
    df_revenue.to_excel(writer, sheet_name='Revenue')
```

## Extensions Available

See `extensions.md` for:
- Interactive Plotly dashboards
- ARIMA time-series forecasting
- Monte Carlo uncertainty analysis
- Streamlit web application
- Network analysis of trade flows
- Machine learning clustering
- Sensitivity analysis

## File Structure

```
tariff-analysis/
├── tariff_analysis.py              # Main script
├── tariff_analysis_notebook.py     # Notebook version
├── test_environment.py             # Environment checker
├── requirements.txt                # Dependencies
├── README.md                       # Full documentation
├── QUICKSTART.md                   # Quick start guide
├── extensions.md                   # Advanced features
├── PROJECT_SUMMARY.md              # This file
├── fig1_historical_tariffs.png     # Generated
├── fig2_revenue_projections.png    # Generated
├── fig3_sectoral_gdp.png          # Generated
├── fig4_regional_tariffs.png      # Generated
├── fig5_commodity_prices.png      # Generated
├── fig6_country_gdp.png           # Generated
├── fig7_revenue_components.png    # Generated
├── fig8_price_correlation.png     # Generated
├── output_summary_metrics.csv     # Generated
├── output_regional_tariffs.csv    # Generated
├── output_revenue_projections.csv # Generated
├── output_sectoral_gdp.csv        # Generated
├── output_country_gdp.csv         # Generated
├── output_commodity_prices.csv    # Generated
└── output_revenue_forecast.csv    # Generated
```

## Performance

- **Runtime**: ~10-15 seconds
- **Memory**: <100MB
- **Output Size**: ~5MB (all files)
- **Python Version**: 3.7+
- **Platform**: Windows, macOS, Linux

## Data Source

Yale Budget Lab  
"State of U.S. Tariffs: February 20, 2026 Update"  
Post-SCOTUS ruling analysis

## License & Usage

This analysis is for educational and research purposes. When using:
- Cite Yale Budget Lab as the data source
- Acknowledge this analysis framework if adapted
- Share modifications with the community

## Support & Troubleshooting

### Common Issues

**Import errors**: Run `pip install -r requirements.txt`

**No plots showing**: Add `matplotlib.use('Agg')` at top

**Memory issues**: Reduce DPI from 300 to 150

**Python version**: Requires 3.7+, upgrade if needed

### Getting Help

1. Run `python test_environment.py` to diagnose
2. Check error messages for missing packages
3. Review QUICKSTART.md for common solutions
4. Verify all files are in same directory

## Next Steps

1. ✓ Run `test_environment.py` to verify setup
2. ✓ Execute `tariff_analysis.py` for full analysis
3. ✓ Review generated PNG visualizations
4. ✓ Explore CSV exports in Excel/spreadsheet
5. ✓ Read `extensions.md` for advanced features
6. ✓ Customize for your specific needs

## Credits

**Data Source**: Yale Budget Lab  
**Analysis Framework**: Custom Python implementation  
**Libraries**: pandas, numpy, scikit-learn, matplotlib  
**Visualization Design**: Professional economic analysis standards

---

**Ready to start?** Run `python tariff_analysis.py` and explore the results!
