# Quick Start Guide

## Installation

1. Ensure Python 3.7+ is installed
2. Install required libraries:

```bash
pip install pandas numpy scikit-learn matplotlib
```

## Running the Analysis

### Option 1: Complete Analysis Script

Run the full automated analysis:

```bash
python tariff_analysis.py
```

This will:
- Load all data
- Compute statistics
- Build regression model
- Generate 8 visualizations
- Export 7 CSV files
- Print comprehensive summary

**Runtime:** ~10-15 seconds

### Option 2: Jupyter-Style Notebook

For step-by-step execution:

```bash
python tariff_analysis_notebook.py
```

This version has clear cell boundaries and can be run section by section if you convert to an actual Jupyter notebook.

## Expected Outputs

### Visualizations (PNG, 300 DPI)
1. `fig1_historical_tariffs.png` - Tariff rates 2015-2025
2. `fig2_revenue_projections.png` - Revenue forecast to 2040
3. `fig3_sectoral_gdp.png` - GDP changes by sector
4. `fig4_regional_tariffs.png` - Regional tariff comparison
5. `fig5_commodity_prices.png` - Commodity price effects
6. `fig6_country_gdp.png` - International GDP impacts
7. `fig7_revenue_components.png` - Revenue breakdown
8. `fig8_price_correlation.png` - Price correlation analysis

### Data Exports (CSV)
1. `output_summary_metrics.csv` - Key indicators
2. `output_regional_tariffs.csv` - Regional rates
3. `output_revenue_projections.csv` - 10-year revenue
4. `output_sectoral_gdp.csv` - Sector impacts
5. `output_country_gdp.csv` - Country impacts
6. `output_commodity_prices.csv` - Price effects
7. `output_revenue_forecast.csv` - Extended forecast

## Key Results at a Glance

After running, you'll see:

```
Total 10-Year Revenue: $927B
Average Annual Revenue: $92.7B
2036 Forecast: $130.7B
Long-Run GDP Impact: -0.1%
Household Income Loss: $618
```

## Customization

### Change Forecast Horizon

Edit line in `tariff_analysis.py`:

```python
# Change from 2041 to your desired end year
future_years = np.arange(2026, 2041).reshape(-1, 1)
```

### Modify Visualizations

Adjust figure size:

```python
plt.rcParams['figure.figsize'] = (16, 8)  # Default is (12, 6)
```

Change color scheme:

```python
# Replace color codes like '#2E86AB' with your preferred colors
```

### Export to Different Formats

Add to end of script:

```python
# Export to Excel
with pd.ExcelWriter('tariff_analysis.xlsx') as writer:
    df_summary.to_excel(writer, sheet_name='Summary')
    df_revenue.to_excel(writer, sheet_name='Revenue')
    # ... add more sheets
```

## Troubleshooting

### Import Errors

```bash
# If you see "No module named 'sklearn'"
pip install scikit-learn

# If you see "No module named 'matplotlib'"
pip install matplotlib
```

### Visualization Issues

If plots don't display:

```python
# Add at the top of script
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
```

### Memory Issues

For large datasets, reduce figure DPI:

```python
plt.savefig('figure.png', dpi=150)  # Instead of 300
```

## Next Steps

1. Review `README.md` for detailed documentation
2. Check `extensions.md` for advanced features
3. Explore individual CSV files for deeper analysis
4. Customize visualizations for presentations

## Quick Modifications

### Add Your Own Data

```python
# Add new scenario
df_revenue['My_Scenario'] = [10, 20, 30, ...]  # Your values

# Plot it
plt.plot(df_revenue['Year'], df_revenue['My_Scenario'], 
         label='My Scenario')
```

### Filter by Year Range

```python
# Analyze only 2030-2035
df_subset = df_revenue[df_revenue['Year'].between(2030, 2035)]
print(df_subset['Current_Dynamic'].sum())
```

### Compare Scenarios

```python
# Calculate IEEPA premium
premium = df_revenue['IEEPA_Dynamic'] - df_revenue['Current_Dynamic']
print(f"Average IEEPA Premium: ${premium.mean():.1f}B")
```

## Support

For issues or questions:
1. Check that all dependencies are installed
2. Verify Python version is 3.7+
3. Ensure data files are in the same directory
4. Review error messages for missing modules

## Performance Tips

- Script runs in ~10 seconds on modern hardware
- Reduce DPI to 150 for faster rendering
- Comment out unused visualizations
- Use `plt.close()` after each plot to free memory
