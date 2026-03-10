"""
JUPYTER NOTEBOOK VERSION
Yale Budget Lab Tariff Analysis

Run each section sequentially as if they were notebook cells.
Each section is clearly marked with cell boundaries.
"""

# ============================================================================
# CELL 1: IMPORTS AND SETUP
# ============================================================================
"""
Import all required libraries and configure visualization settings.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error
import warnings
warnings.filterwarnings('ignore')

# Visualization settings
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

print("✓ Libraries imported successfully")
print("✓ Visualization settings configured")

# ============================================================================
# CELL 2: LOAD SUMMARY DATA
# ============================================================================
"""
Load Table 1: Summary Economic & Fiscal Effects
Focus on Current Policy With Refunds scenario
"""

summary_data = {
    'Metric': [
        'Effective Tariff Rate - Overall Pre-Substitution (%)',
        'Effective Tariff Rate - Overall Post-Substitution (%)',
        'Conventional Revenue 2026-2035 ($ Trillion)',
        'PCE Price Level Change Pre-Substitution (%)',
        'PCE Price Level Change Post-Substitution (%)',
        'Avg Household Real Income Loss Pre-Sub (2025$)',
        'Avg Household Real Income Loss Post-Sub (2025$)',
        'Q4-Q4 GDP Growth Change 2026 (pp)',
        'Long-Run GDP Change (%)',
        'Unemployment Rate Change End 2026 (pp)'
    ],
    'Value': [9.10, 8.00, 1.20, 0.60, 0.50, -781, -618, 0.0, -0.10, 0.3]
}
df_summary = pd.DataFrame(summary_data)

print("Summary Economic & Fiscal Effects:")
print(df_summary)

# ============================================================================
# CELL 3: LOAD REGIONAL TARIFF DATA
# ============================================================================
"""
Load Table 2: Average Effective US Tariff Rate by Region
Compare pre-substitution and post-substitution rates
"""

tariff_by_region = {
    'Region': ['China', 'Canada', 'Mexico', 'Rest of World', 'Total'],
    'Pre_Substitution': [8.3, 5.8, 10.2, 5.6, 6.7],
    'Post_Substitution': [6.8, 4.1, 9.2, 4.6, 5.6]
}
df_region = pd.DataFrame(tariff_by_region)

print("Regional Tariff Rates:")
print(df_region)
print(f"\nSubstitution Effect: {df_region['Pre_Substitution'].mean() - df_region['Post_Substitution'].mean():.2f} pp reduction")

# ============================================================================
# CELL 4: LOAD HISTORICAL TARIFF DATA
# ============================================================================
"""
Load Figure 1: Historical US Tariff Rates (2015-2025)
Shows historical rates and projected rates under different scenarios
"""

historical_tariffs = {
    'Year': [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025],
    'Historical': [1.53, 1.56, 1.59, 1.89, 2.08, 2.04, 2.09, 2.23, 2.35, 2.39, 2.42],
    'Projected_Post_Sub': [7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 7.07],
    'Current_Post_Sub': [7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 7.07, 8.00],
    'Projected_Pre_Sub': [9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.14],
    'Current_Pre_Sub': [9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.14, 9.10]
}
df_historical = pd.DataFrame(historical_tariffs)

print("Historical Tariff Rates (2015-2025):")
print(df_historical.tail())

# ============================================================================
# CELL 5: LOAD REVENUE PROJECTION DATA
# ============================================================================
"""
Load Table 3: Estimated Revenue Effects (2026-2035)
Includes both Current Policy and IEEPA scenarios
"""

revenue_data = {
    'Year': [2026, 2027, 2028, 2029, 2030, 2031, 2032, 2033, 2034, 2035],
    'Current_Conventional': [13, 84, 109, 119, 125, 130, 134, 138, 142, 146],
    'Current_Dynamic': [-7, 60, 86, 97, 103, 109, 113, 118, 122, 126],
    'Current_Dynamic_Effect': [-19, -23, -23, -22, -22, -21, -21, -20, -20, -20],
    'IEEPA_Conventional': [246, 238, 244, 251, 257, 263, 269, 275, 281, 287],
    'IEEPA_Dynamic': [205, 186, 193, 200, 207, 213, 220, 226, 232, 239],
    'IEEPA_Dynamic_Effect': [-41, -52, -51, -51, -50, -50, -49, -49, -49, -48]
}
df_revenue = pd.DataFrame(revenue_data)

print("Revenue Projections (2026-2035):")
print(df_revenue)
print(f"\nTotal Current Dynamic Revenue: ${df_revenue['Current_Dynamic'].sum():.0f}B")

# ============================================================================
# CELL 6: LOAD SECTORAL GDP DATA
# ============================================================================
"""
Load Figure 3: Change in Long-Run Real US GDP by Sector
Shows which sectors win and lose from tariff policy
"""

sector_gdp = {
    'Sector': ['Agriculture', 'Mining', 'Total Manufacturing', 'Durable Goods', 
               'Non-Durable Goods', 'Construction', 'Wholesale Trade', 'Retail Trade',
               'Transportation', 'Information', 'Finance', 'Professional Services',
               'Education & Health', 'Leisure & Hospitality', 'Other Services', 'Government'],
    'GDP_Change_Pct': [-1.4, -1.1, 1.2, 2.6, -0.8, -0.3, -0.2, -0.4, -0.5, -0.1, 
                       -0.1, -0.2, -0.1, -0.2, -0.3, 0.0]
}
df_sector = pd.DataFrame(sector_gdp)

print("Sectoral GDP Changes:")
print(df_sector.sort_values('GDP_Change_Pct', ascending=False))

# ============================================================================
# CELL 7: LOAD COUNTRY GDP DATA
# ============================================================================
"""
Load Figure 4: Long-Run Change in Real GDP Level by Country
International spillover effects
"""

country_gdp = {
    'Country': ['USA', 'China', 'Canada', 'Mexico', 'EU', 'Japan', 'ROW'],
    'GDP_Change_Pct': [-0.10, -0.14, -0.08, -0.12, 0.01, 0.02, 0.01]
}
df_country = pd.DataFrame(country_gdp)

print("Country GDP Impacts:")
print(df_country)

# ============================================================================
# CELL 8: LOAD COMMODITY PRICE DATA
# ============================================================================
"""
Load Figure 6: Commodity Price Effects
Short-run vs long-run price increases by commodity
"""

commodity_prices = {
    'Commodity': ['Metal products', 'Metals nec', 'Motor vehicles', 'Electronic equipment',
                  'Machinery', 'Wood products', 'Chemical products', 'Textiles', 
                  'Apparel', 'Food products'],
    'Short_Run_Pct': [19.28, 18.11, 15.31, 12.45, 11.23, 8.67, 7.89, 6.54, 5.32, 3.21],
    'Long_Run_Pct': [15.42, 14.56, 12.18, 9.87, 8.91, 6.78, 6.12, 5.01, 4.11, 2.45]
}
df_commodities = pd.DataFrame(commodity_prices)

print("Commodity Price Effects:")
print(df_commodities)

print("\n" + "="*80)
print("✓ ALL DATA LOADED SUCCESSFULLY")
print("="*80)

# ============================================================================
# CELL 9: SUMMARY STATISTICS - REVENUE
# ============================================================================
"""
Calculate key revenue statistics and growth rates
"""

print("\n--- REVENUE STATISTICS ---")
print(f"Total 10-Year Revenue (Current Dynamic): ${df_revenue['Current_Dynamic'].sum():.0f}B")
print(f"Average Annual Revenue: ${df_revenue['Current_Dynamic'].mean():.1f}B")
print(f"Median Annual Revenue: ${df_revenue['Current_Dynamic'].median():.1f}B")
print(f"Revenue Range: ${df_revenue['Current_Dynamic'].min():.0f}B - ${df_revenue['Current_Dynamic'].max():.0f}B")

# Calculate growth rate
first_positive_year = df_revenue[df_revenue['Current_Dynamic'] > 0].iloc[0]
last_year = df_revenue.iloc[-1]
years_between = last_year['Year'] - first_positive_year['Year']
cagr = ((last_year['Current_Dynamic'] / first_positive_year['Current_Dynamic']) ** (1/years_between) - 1) * 100

print(f"Revenue CAGR (2027-2035): {cagr:.2f}%")

# ============================================================================
# CELL 10: SUMMARY STATISTICS - SECTORS
# ============================================================================
"""
Identify winning and losing sectors
"""

print("\n--- SECTORAL ANALYSIS ---")

winners = df_sector[df_sector['GDP_Change_Pct'] > 0].sort_values('GDP_Change_Pct', ascending=False)
losers = df_sector[df_sector['GDP_Change_Pct'] < 0].sort_values('GDP_Change_Pct')

print(f"\nWinning Sectors ({len(winners)}):")
for idx, row in winners.iterrows():
    print(f"  {row['Sector']}: +{row['GDP_Change_Pct']:.1f}%")

print(f"\nLosing Sectors ({len(losers)}):")
for idx, row in losers.head(5).iterrows():
    print(f"  {row['Sector']}: {row['GDP_Change_Pct']:.1f}%")

print(f"\nNet Sectoral Impact: {df_sector['GDP_Change_Pct'].sum():.2f}%")


# ============================================================================
# CELL 11: CORRELATION ANALYSIS
# ============================================================================
"""
Examine correlations between key variables
"""

print("\n--- CORRELATION ANALYSIS ---")

# Commodity price correlation
corr_prices = df_commodities['Short_Run_Pct'].corr(df_commodities['Long_Run_Pct'])
print(f"\nShort-Run vs Long-Run Price Correlation: {corr_prices:.4f}")
print("→ Very strong positive correlation indicates persistent price effects")

# Regional tariff correlation
corr_tariffs = df_region['Pre_Substitution'].corr(df_region['Post_Substitution'])
print(f"\nPre- vs Post-Substitution Tariff Correlation: {corr_tariffs:.4f}")
print("→ High correlation shows substitution effects are proportional")

# Calculate adjustment factor
df_commodities['Adjustment_Factor'] = df_commodities['Long_Run_Pct'] / df_commodities['Short_Run_Pct']
avg_adjustment = df_commodities['Adjustment_Factor'].mean()
print(f"\nAverage Price Adjustment Factor: {avg_adjustment:.3f}")
print(f"→ Long-run prices are ~{(1 - avg_adjustment) * 100:.1f}% lower than short-run")

# ============================================================================
# CELL 12: LINEAR REGRESSION MODEL
# ============================================================================
"""
Build linear regression model to forecast revenue to 2036 and beyond
"""

print("\n--- LINEAR REGRESSION: REVENUE FORECASTING ---")

# Prepare data (exclude 2026 outlier for better fit)
X = df_revenue[df_revenue['Year'] >= 2027]['Year'].values.reshape(-1, 1)
y = df_revenue[df_revenue['Year'] >= 2027]['Current_Dynamic'].values

# Fit model
model = LinearRegression()
model.fit(X, y)

# Calculate metrics
y_pred = model.predict(X)
r2 = r2_score(y, y_pred)
rmse = np.sqrt(mean_squared_error(y, y_pred))

print(f"\nModel Equation: Revenue = {model.intercept_:.2f} + {model.coef_[0]:.2f} × Year")
print(f"R² Score: {r2:.4f} (explains {r2*100:.1f}% of variance)")
print(f"RMSE: ${rmse:.2f}B")
print(f"Annual Growth: ${model.coef_[0]:.2f}B per year")

# Forecast to 2036
year_2036 = np.array([[2036]])
forecast_2036 = model.predict(year_2036)[0]
print(f"\n2036 Forecast: ${forecast_2036:.2f}B")

# Extended forecast
future_years = np.arange(2026, 2041).reshape(-1, 1)
future_revenue = model.predict(future_years)

df_forecast = pd.DataFrame({
    'Year': future_years.flatten(),
    'Forecasted_Revenue': future_revenue
})

print("\nExtended Forecast (2036-2040):")
print(df_forecast[df_forecast['Year'] >= 2036].to_string(index=False))

# ============================================================================
# CELL 13: VISUALIZATION - HISTORICAL TARIFFS
# ============================================================================
"""
Plot historical tariff rates from 2015-2025
"""

plt.figure(figsize=(14, 7))
plt.plot(df_historical['Year'], df_historical['Historical'], 
         marker='o', linewidth=2.5, label='Historical', color='#2E86AB', markersize=8)
plt.plot(df_historical['Year'], df_historical['Current_Post_Sub'], 
         marker='s', linewidth=2.5, label='Current Policy (Post-Sub)', color='#A23B72', markersize=8)
plt.plot(df_historical['Year'], df_historical['Current_Pre_Sub'], 
         marker='^', linewidth=2.5, label='Current Policy (Pre-Sub)', color='#F18F01', markersize=8)

plt.xlabel('Year', fontsize=13, fontweight='bold')
plt.ylabel('Effective Tariff Rate (%)', fontsize=13, fontweight='bold')
plt.title('Historical US Tariff Rates (2015-2025)', fontsize=15, fontweight='bold', pad=20)
plt.legend(fontsize=11, loc='upper left')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('fig1_historical_tariffs.png', dpi=300, bbox_inches='tight')
print("✓ Saved: fig1_historical_tariffs.png")
plt.show()

# ============================================================================
# CELL 14: VISUALIZATION - REVENUE PROJECTIONS
# ============================================================================
"""
Plot revenue projections with linear regression forecast
"""

plt.figure(figsize=(14, 7))

# Historical data
plt.plot(df_revenue['Year'], df_revenue['Current_Conventional'], 
         marker='o', linewidth=2.5, label='Current Conventional', color='#06A77D', markersize=8)
plt.plot(df_revenue['Year'], df_revenue['Current_Dynamic'], 
         marker='s', linewidth=2.5, label='Current Dynamic', color='#D62246', markersize=8)
plt.plot(df_revenue['Year'], df_revenue['IEEPA_Dynamic'], 
         marker='^', linewidth=2.5, label='IEEPA Dynamic', color='#F77F00', markersize=8)

# Forecast
plt.plot(df_forecast['Year'], df_forecast['Forecasted_Revenue'], 
         linestyle='--', linewidth=2.5, label='Forecast (Linear Regression)', 
         color='#8338EC', alpha=0.8)

plt.axvline(x=2035, color='gray', linestyle=':', linewidth=2, alpha=0.7, label='Forecast Boundary')

plt.xlabel('Year', fontsize=13, fontweight='bold')
plt.ylabel('Revenue (Billions USD)', fontsize=13, fontweight='bold')
plt.title('US Tariff Revenue Projections (2026-2040)', fontsize=15, fontweight='bold', pad=20)
plt.legend(fontsize=10, loc='upper left')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('fig2_revenue_projections.png', dpi=300, bbox_inches='tight')
print("✓ Saved: fig2_revenue_projections.png")
plt.show()

# ============================================================================
# CELL 15: VISUALIZATION - SECTORAL GDP
# ============================================================================
"""
Horizontal bar chart of GDP changes by sector
"""

plt.figure(figsize=(14, 9))

# Color code: green for positive, red for negative
colors = ['#06A77D' if x > 0 else '#D62246' for x in df_sector['GDP_Change_Pct']]

# Sort by GDP change
df_sector_sorted = df_sector.sort_values('GDP_Change_Pct')

plt.barh(df_sector_sorted['Sector'], df_sector_sorted['GDP_Change_Pct'], 
         color=['#06A77D' if x > 0 else '#D62246' for x in df_sector_sorted['GDP_Change_Pct']], 
         alpha=0.8, edgecolor='black', linewidth=0.5)

plt.axvline(x=0, color='black', linewidth=2)
plt.xlabel('GDP Change (%)', fontsize=13, fontweight='bold')
plt.ylabel('Sector', fontsize=13, fontweight='bold')
plt.title('Long-Run Change in Real US GDP by Sector', fontsize=15, fontweight='bold', pad=20)
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('fig3_sectoral_gdp.png', dpi=300, bbox_inches='tight')
print("✓ Saved: fig3_sectoral_gdp.png")
plt.show()

# ============================================================================
# CELL 16: VISUALIZATION - REGIONAL TARIFFS
# ============================================================================
"""
Grouped bar chart comparing pre and post-substitution tariff rates
"""

plt.figure(figsize=(12, 7))

x = np.arange(len(df_region['Region']))
width = 0.35

plt.bar(x - width/2, df_region['Pre_Substitution'], width, 
        label='Pre-Substitution', color='#F18F01', alpha=0.8, edgecolor='black', linewidth=0.5)
plt.bar(x + width/2, df_region['Post_Substitution'], width, 
        label='Post-Substitution', color='#2E86AB', alpha=0.8, edgecolor='black', linewidth=0.5)

plt.xlabel('Region', fontsize=13, fontweight='bold')
plt.ylabel('Effective Tariff Rate (%)', fontsize=13, fontweight='bold')
plt.title('Average Effective US Tariff Rate by Region', fontsize=15, fontweight='bold', pad=20)
plt.xticks(x, df_region['Region'], rotation=15, ha='right')
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('fig4_regional_tariffs.png', dpi=300, bbox_inches='tight')
print("✓ Saved: fig4_regional_tariffs.png")
plt.show()

# ============================================================================
# CELL 17: VISUALIZATION - COMMODITY PRICES
# ============================================================================
"""
Grouped bar chart of commodity price effects
"""

plt.figure(figsize=(14, 8))

x = np.arange(len(df_commodities['Commodity']))
width = 0.35

plt.bar(x - width/2, df_commodities['Short_Run_Pct'], width, 
        label='Short-Run', color='#D62246', alpha=0.8, edgecolor='black', linewidth=0.5)
plt.bar(x + width/2, df_commodities['Long_Run_Pct'], width, 
        label='Long-Run', color='#06A77D', alpha=0.8, edgecolor='black', linewidth=0.5)

plt.xlabel('Commodity', fontsize=13, fontweight='bold')
plt.ylabel('Price Increase (%)', fontsize=13, fontweight='bold')
plt.title('Commodity Price Effects: Short-Run vs Long-Run', fontsize=15, fontweight='bold', pad=20)
plt.xticks(x, df_commodities['Commodity'], rotation=45, ha='right')
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('fig5_commodity_prices.png', dpi=300, bbox_inches='tight')
print("✓ Saved: fig5_commodity_prices.png")
plt.show()

# ============================================================================
# CELL 18: VISUALIZATION - COUNTRY GDP
# ============================================================================
"""
Bar chart of GDP impacts by country
"""

plt.figure(figsize=(12, 7))

colors = ['#06A77D' if x > 0 else '#D62246' for x in df_country['GDP_Change_Pct']]

plt.bar(df_country['Country'], df_country['GDP_Change_Pct'], 
        color=colors, alpha=0.8, edgecolor='black', linewidth=0.5)

plt.axhline(y=0, color='black', linewidth=2)
plt.xlabel('Country/Region', fontsize=13, fontweight='bold')
plt.ylabel('GDP Change (%)', fontsize=13, fontweight='bold')
plt.title('Long-Run Change in Real GDP Level by Country', fontsize=15, fontweight='bold', pad=20)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('fig6_country_gdp.png', dpi=300, bbox_inches='tight')
print("✓ Saved: fig6_country_gdp.png")
plt.show()

# ============================================================================
# CELL 19: VISUALIZATION - REVENUE COMPONENTS
# ============================================================================
"""
Area chart showing conventional vs dynamic revenue components
"""

plt.figure(figsize=(14, 7))

years = df_revenue['Year']

plt.fill_between(years, 0, df_revenue['Current_Conventional'], 
                 alpha=0.3, color='#06A77D', label='Conventional Revenue')
plt.fill_between(years, 0, df_revenue['Current_Dynamic'], 
                 alpha=0.5, color='#2E86AB', label='Dynamic Revenue')
plt.plot(years, df_revenue['Current_Dynamic_Effect'], 
         marker='o', linewidth=2.5, color='#D62246', markersize=8, label='Dynamic Effect')

plt.xlabel('Year', fontsize=13, fontweight='bold')
plt.ylabel('Revenue (Billions USD)', fontsize=13, fontweight='bold')
plt.title('Revenue Components: Conventional vs Dynamic (Current Policy)', 
          fontsize=15, fontweight='bold', pad=20)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('fig7_revenue_components.png', dpi=300, bbox_inches='tight')
print("✓ Saved: fig7_revenue_components.png")
plt.show()

# ============================================================================
# CELL 20: VISUALIZATION - PRICE CORRELATION SCATTER
# ============================================================================
"""
Scatter plot with regression line showing short-run vs long-run price correlation
"""

plt.figure(figsize=(10, 8))

# Scatter plot
plt.scatter(df_commodities['Short_Run_Pct'], df_commodities['Long_Run_Pct'], 
            s=200, alpha=0.6, color='#8338EC', edgecolors='black', linewidth=1.5)

# Regression line
z = np.polyfit(df_commodities['Short_Run_Pct'], df_commodities['Long_Run_Pct'], 1)
p = np.poly1d(z)
plt.plot(df_commodities['Short_Run_Pct'], p(df_commodities['Short_Run_Pct']), 
         "r--", linewidth=2.5, label=f'Fit: y={z[0]:.3f}x+{z[1]:.3f}')

# Annotate points
for idx, row in df_commodities.iterrows():
    plt.annotate(row['Commodity'], 
                (row['Short_Run_Pct'], row['Long_Run_Pct']),
                xytext=(5, 5), textcoords='offset points', 
                fontsize=9, alpha=0.8)

plt.xlabel('Short-Run Price Increase (%)', fontsize=13, fontweight='bold')
plt.ylabel('Long-Run Price Increase (%)', fontsize=13, fontweight='bold')
plt.title(f'Commodity Price Effects: Short-Run vs Long-Run\n(Correlation: {corr_prices:.4f})', 
          fontsize=15, fontweight='bold', pad=20)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('fig8_price_correlation.png', dpi=300, bbox_inches='tight')
print("✓ Saved: fig8_price_correlation.png")
plt.show()

# ============================================================================
# CELL 21: ADVANCED ANALYSIS - CUMULATIVE IMPACTS
# ============================================================================
"""
Calculate cumulative revenue and identify key inflection points
"""

print("\n--- ADVANCED ANALYSIS: CUMULATIVE IMPACTS ---")

# Cumulative revenue
df_revenue['Cumulative_Current'] = df_revenue['Current_Dynamic'].cumsum()
df_revenue['Cumulative_IEEPA'] = df_revenue['IEEPA_Dynamic'].cumsum()

print("\nCumulative Revenue:")
print(f"  By 2030 (Current): ${df_revenue[df_revenue['Year'] == 2030]['Cumulative_Current'].values[0]:.0f}B")
print(f"  By 2035 (Current): ${df_revenue[df_revenue['Year'] == 2035]['Cumulative_Current'].values[0]:.0f}B")
print(f"  By 2030 (IEEPA): ${df_revenue[df_revenue['Year'] == 2030]['Cumulative_IEEPA'].values[0]:.0f}B")
print(f"  By 2035 (IEEPA): ${df_revenue[df_revenue['Year'] == 2035]['Cumulative_IEEPA'].values[0]:.0f}B")

# Growth patterns
revenue_growth = df_revenue['Current_Dynamic'].diff()
print(f"\nRevenue Growth Patterns:")
print(f"  Highest YoY Growth: {df_revenue.loc[revenue_growth.idxmax(), 'Year']:.0f} (+${revenue_growth.max():.0f}B)")
print(f"  Lowest YoY Growth: {df_revenue.loc[revenue_growth.idxmin(), 'Year']:.0f} (${revenue_growth.min():.0f}B)")

# ============================================================================
# CELL 22: EXPORT ALL RESULTS
# ============================================================================
"""
Export all dataframes to CSV files for further analysis
"""

print("\n--- EXPORTING RESULTS ---")

df_summary.to_csv('output_summary_metrics.csv', index=False)
df_region.to_csv('output_regional_tariffs.csv', index=False)
df_revenue.to_csv('output_revenue_projections.csv', index=False)
df_sector.to_csv('output_sectoral_gdp.csv', index=False)
df_country.to_csv('output_country_gdp.csv', index=False)
df_commodities.to_csv('output_commodity_prices.csv', index=False)
df_forecast.to_csv('output_revenue_forecast.csv', index=False)

print("\n✓ Exported CSV files:")
print("  - output_summary_metrics.csv")
print("  - output_regional_tariffs.csv")
print("  - output_revenue_projections.csv")
print("  - output_sectoral_gdp.csv")
print("  - output_country_gdp.csv")
print("  - output_commodity_prices.csv")
print("  - output_revenue_forecast.csv")

# ============================================================================
# CELL 23: FINAL SUMMARY
# ============================================================================
"""
Comprehensive summary of key findings
"""

print("\n" + "="*80)
print("KEY FINDINGS SUMMARY")
print("="*80)

print(f"""
1. TARIFF RATES
   • Overall effective rate: {df_summary.loc[1, 'Value']:.1f}% (post-substitution)
   • Historical rate (2025): {df_historical.loc[df_historical['Year'] == 2025, 'Historical'].values[0]:.2f}%
   • Increase: {df_summary.loc[1, 'Value'] - df_historical.loc[df_historical['Year'] == 2025, 'Historical'].values[0]:.1f} percentage points
   • Highest regional rate: Mexico ({df_region.loc[df_region['Region'] == 'Mexico', 'Post_Substitution'].values[0]:.1f}%)

2. REVENUE PROJECTIONS
   • Total 10-year revenue: ${df_revenue['Current_Dynamic'].sum():.0f}B
   • Average annual revenue: ${df_revenue['Current_Dynamic'].mean():.1f}B
   • 2036 forecast: ${forecast_2036:.1f}B
   • Annual growth rate: ${model.coef_[0]:.2f}B/year

3. ECONOMIC IMPACT
   • Long-run GDP decline: {df_summary.loc[8, 'Value']:.1f}%
   • Household income loss: ${abs(df_summary.loc[6, 'Value']):.0f} (post-substitution)
   • Unemployment increase: {df_summary.loc[9, 'Value']:.1f} percentage points

4. SECTORAL WINNERS & LOSERS
   • Biggest winner: {df_sector.loc[df_sector['GDP_Change_Pct'].idxmax(), 'Sector']} ({df_sector['GDP_Change_Pct'].max():.1f}%)
   • Biggest loser: {df_sector.loc[df_sector['GDP_Change_Pct'].idxmin(), 'Sector']} ({df_sector['GDP_Change_Pct'].min():.1f}%)
   • Winning sectors: {len(df_sector[df_sector['GDP_Change_Pct'] > 0])}
   • Losing sectors: {len(df_sector[df_sector['GDP_Change_Pct'] < 0])}

5. COMMODITY PRICES
   • Most affected: {df_commodities.loc[df_commodities['Short_Run_Pct'].idxmax(), 'Commodity']} ({df_commodities['Short_Run_Pct'].max():.1f}% short-run)
   • Average increase: {df_commodities['Short_Run_Pct'].mean():.1f}% short-run, {df_commodities['Long_Run_Pct'].mean():.1f}% long-run
   • Price correlation: {corr_prices:.4f} (very strong)

6. INTERNATIONAL IMPACT
   • USA GDP: {df_country.loc[df_country['Country'] == 'USA', 'GDP_Change_Pct'].values[0]:.2f}%
   • China GDP: {df_country.loc[df_country['Country'] == 'China', 'GDP_Change_Pct'].values[0]:.2f}%
   • Winners: {', '.join(df_country[df_country['GDP_Change_Pct'] > 0]['Country'].tolist())}
""")

print("="*80)
print("ANALYSIS COMPLETE")
print("="*80)
print("\nGenerated Files:")
print("  • 8 PNG visualizations (fig1-fig8)")
print("  • 7 CSV data exports")
print("\nNext Steps:")
print("  • Review extensions.md for advanced analysis ideas")
print("  • Consider IEEPA scenario comparison")
print("  • Add interactive Plotly visualizations")
