# Yale Budget Lab Tariff Analysis Project

A comprehensive data science analysis of U.S. tariff impacts based on the Yale Budget Lab's "State of U.S. Tariffs: February 20, 2026 Update" report.

## Project Overview

This project analyzes the economic and fiscal effects of U.S. tariff policies following the SCOTUS ruling, including:
- Revenue projections (2026-2035) with forecasting to 2040
- Sectoral GDP changes across 16 economic sectors
- Commodity price effects (short-run vs long-run)
- Historical tariff rate trends (2015-2025)
- Regional tariff comparisons (China, Canada, Mexico, ROW)
- International GDP impacts across 7 countries/regions

## Requirements

```
pandas
numpy
scikit-learn
matplotlib
```

Install with:
```bash
pip install pandas numpy scikit-learn matplotlib
```

## Usage

Run the complete analysis:
```bash
python tariff_analysis.py
```

This will:
1. Load all data from the Yale Budget Lab report
2. Compute summary statistics
3. Perform correlation analysis
4. Build linear regression model for revenue forecasting
5. Generate 8 publication-quality visualizations
6. Export results to CSV files

## Outputs

### Visualizations (PNG files)
- `fig1_historical_tariffs.png` - Historical US tariff rates (2015-2025)
- `fig2_revenue_projections.png` - Revenue projections with forecast to 2040
- `fig3_sectoral_gdp.png` - Long-run GDP changes by sector
- `fig4_regional_tariffs.png` - Regional tariff rate comparisons
- `fig5_commodity_prices.png` - Commodity price effects
- `fig6_country_gdp.png` - International GDP impacts
- `fig7_revenue_components.png` - Conventional vs dynamic revenue
- `fig8_price_correlation.png` - Short-run vs long-run price correlation

### Data Exports (CSV files)
- `output_summary_metrics.csv` - Key economic indicators
- `output_regional_tariffs.csv` - Tariff rates by region
- `output_revenue_projections.csv` - 10-year revenue data
- `output_sectoral_gdp.csv` - GDP changes by sector
- `output_country_gdp.csv` - International GDP impacts
- `output_commodity_prices.csv` - Commodity price effects
- `output_revenue_forecast.csv` - Extended forecast to 2040

## Key Findings

### Tariff Rates
- Overall effective rate: 8.0% (post-substitution), up from 2.42% historical
- Highest regional rate: Mexico (9.2%)
- Substitution reduces rates by ~1.1 percentage points

### Revenue
- Total 10-year revenue (2026-2035): $927B (dynamic scoring)
- Average annual revenue: $92.7B
- Forecasted 2036 revenue: $130.7B

### Economic Impact
- Long-run GDP decline: -0.1%
- Average household income loss: $618 (post-substitution)
- Unemployment increase: 0.3 percentage points

### Sectoral Winners & Losers
- Biggest winner: Durable Goods Manufacturing (+2.6%)
- Biggest loser: Agriculture (-1.4%)

### Commodity Prices
- Most affected: Metal products (+19.3% short-run)
- Strong correlation (r=0.998) between short and long-run effects

## Project Structure

```
.
├── tariff_analysis.py          # Main analysis script
├── tariff_analysis_notebook.py # Jupyter-style notebook version
├── README.md                    # This file
├── extensions.md                # Suggested project extensions
├── fig*.png                     # Generated visualizations (8 files)
└── output_*.csv                 # Exported data (7 files)
```

## Analysis Sections

1. **Data Loading** - Import all tables and figures from the report
2. **Summary Statistics** - Compute key metrics and aggregations
3. **Correlation Analysis** - Examine relationships between variables
4. **Linear Regression** - Forecast revenue to 2036 and beyond
5. **Visualizations** - Generate 8 publication-quality charts
6. **Advanced Analysis** - Cumulative impacts and inflection points
7. **Export Results** - Save all outputs to CSV
8. **Key Findings** - Comprehensive summary

## Extensions

See `extensions.md` for suggested enhancements:
- Interactive Plotly dashboards
- IEEPA scenario comparison
- Time-series forecasting with ARIMA
- Monte Carlo simulation for uncertainty
- Distributional analysis by income decile
- Trade flow network analysis

## Data Source

Yale Budget Lab - "State of U.S. Tariffs: February 20, 2026 Update"

## License

This analysis is for educational and research purposes.
