# Suggested Project Extensions

## 1. Interactive Visualizations with Plotly

Replace matplotlib with Plotly for interactive charts:

```python
import plotly.express as px
import plotly.graph_objects as go

# Interactive revenue projection
fig = go.Figure()
fig.add_trace(go.Scatter(x=df_revenue['Year'], y=df_revenue['Current_Dynamic'],
                         mode='lines+markers', name='Current Dynamic'))
fig.add_trace(go.Scatter(x=df_revenue['Year'], y=df_revenue['IEEPA_Dynamic'],
                         mode='lines+markers', name='IEEPA Dynamic'))
fig.update_layout(title='Interactive Revenue Projections',
                  xaxis_title='Year', yaxis_title='Revenue ($B)')
fig.write_html('interactive_revenue.html')
```

## 2. IEEPA Scenario Comparison

Add comprehensive comparison between Current Policy and IEEPA Upheld:

```python
# Calculate scenario differences
df_revenue['IEEPA_Premium'] = df_revenue['IEEPA_Dynamic'] - df_revenue['Current_Dynamic']
df_revenue['IEEPA_Premium_Pct'] = (df_revenue['IEEPA_Premium'] / df_revenue['Current_Dynamic']) * 100

# Visualize scenario comparison
plt.figure(figsize=(14, 7))
plt.bar(df_revenue['Year'], df_revenue['IEEPA_Premium'], color='#8338EC', alpha=0.7)
plt.title('Revenue Premium: IEEPA vs Current Policy')
plt.ylabel('Additional Revenue ($B)')
plt.xlabel('Year')
```

## 3. Time-Series Forecasting with ARIMA

Use ARIMA for more sophisticated forecasting:

```python
from statsmodels.tsa.arima.model import ARIMA

# Fit ARIMA model
model = ARIMA(df_revenue['Current_Dynamic'], order=(1, 1, 1))
fitted = model.fit()

# Forecast 10 years ahead
forecast = fitted.forecast(steps=10)
forecast_years = range(2036, 2046)

# Compare with linear regression
```

## 4. Monte Carlo Simulation for Uncertainty

Add uncertainty bands to revenue projections:

```python
import numpy as np

# Simulate 1000 scenarios with random shocks
n_simulations = 1000
simulations = []

for _ in range(n_simulations):
    shock = np.random.normal(0, rmse, len(future_years))
    sim_revenue = future_revenue + shock
    simulations.append(sim_revenue)

# Calculate confidence intervals
lower_bound = np.percentile(simulations, 5, axis=0)
upper_bound = np.percentile(simulations, 95, axis=0)

# Plot with uncertainty bands
plt.fill_between(future_years.flatten(), lower_bound, upper_bound, 
                 alpha=0.3, label='90% Confidence Interval')
```

## 5. Distributional Analysis by Income Decile

Expand Figure 5 data and analyze distributional effects:

```python
# Add distributional data
income_deciles = {
    'Decile': range(1, 11),
    'Pct_Income_Loss': [-1.1, -1.0, -0.9, -0.8, -0.7, -0.6, -0.5, -0.5, -0.4, -0.4],
    'Dollar_Loss': [-430, -520, -610, -740, -870, -1020, -1180, -1360, -1560, -1809]
}
df_distribution = pd.DataFrame(income_deciles)

# Calculate progressivity index
# Negative = regressive (lower incomes pay more as % of income)
progressivity = np.corrcoef(df_distribution['Decile'], 
                            df_distribution['Pct_Income_Loss'])[0, 1]
```

## 6. Elasticity Analysis

Calculate price elasticities and substitution effects:

```python
# Calculate implied elasticity from pre/post substitution
df_region['Elasticity'] = (df_region['Post_Substitution'] - df_region['Pre_Substitution']) / df_region['Pre_Substitution']

# Estimate demand response
df_commodities['Demand_Change'] = -0.5 * df_commodities['Short_Run_Pct']  # Assume elasticity of -0.5
```

## 7. Trade Flow Network Analysis

Visualize trade relationships and tariff impacts:

```python
import networkx as nx

# Create trade network
G = nx.DiGraph()
G.add_edge('USA', 'China', weight=8.3)
G.add_edge('USA', 'Canada', weight=5.8)
G.add_edge('USA', 'Mexico', weight=10.2)
G.add_edge('USA', 'ROW', weight=5.6)

# Visualize with node sizes proportional to GDP impact
```

## 8. Dashboard with Streamlit

Create an interactive web dashboard:

```python
import streamlit as st

st.title('Yale Budget Lab Tariff Analysis Dashboard')

# Sidebar controls
scenario = st.sidebar.selectbox('Select Scenario', ['Current Policy', 'IEEPA Upheld'])
year_range = st.sidebar.slider('Year Range', 2026, 2040, (2026, 2035))

# Dynamic visualizations based on user input
if scenario == 'Current Policy':
    st.line_chart(df_revenue[['Year', 'Current_Dynamic']].set_index('Year'))
else:
    st.line_chart(df_revenue[['Year', 'IEEPA_Dynamic']].set_index('Year'))
```

## 9. Sensitivity Analysis

Test how results change with different assumptions:

```python
# Vary key parameters
substitution_rates = np.linspace(0.5, 1.5, 10)
results = []

for rate in substitution_rates:
    adjusted_revenue = df_revenue['Current_Dynamic'] * rate
    total = adjusted_revenue.sum()
    results.append({'Rate': rate, 'Total_Revenue': total})

df_sensitivity = pd.DataFrame(results)

# Visualize sensitivity
plt.plot(df_sensitivity['Rate'], df_sensitivity['Total_Revenue'])
plt.title('Revenue Sensitivity to Substitution Rate')
```

## 10. Comparative Analysis with Historical Tariff Episodes

Compare current policy to historical episodes:

```python
# Add historical comparison data
historical_episodes = {
    'Episode': ['Smoot-Hawley (1930)', 'Kennedy Round (1967)', 
                'Tokyo Round (1979)', 'Uruguay Round (1994)', 'Current (2026)'],
    'Avg_Rate': [19.8, 8.7, 6.4, 3.5, 8.0],
    'GDP_Impact': [-2.0, 0.5, 0.3, 0.8, -0.1]
}
df_historical_comparison = pd.DataFrame(historical_episodes)

# Visualize historical context
```

## 11. Machine Learning for Pattern Recognition

Use clustering to identify similar sectors:

```python
from sklearn.cluster import KMeans

# Prepare features (GDP change, employment change, etc.)
X = df_sector[['GDP_Change_Pct']].values

# Cluster sectors
kmeans = KMeans(n_clusters=3, random_state=42)
df_sector['Cluster'] = kmeans.fit_predict(X)

# Analyze cluster characteristics
```

## 12. Export to Excel with Formatting

Create a professional Excel report:

```python
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

# Create Excel writer
with pd.ExcelWriter('tariff_analysis_report.xlsx', engine='openpyxl') as writer:
    df_summary.to_excel(writer, sheet_name='Summary', index=False)
    df_revenue.to_excel(writer, sheet_name='Revenue', index=False)
    df_sector.to_excel(writer, sheet_name='Sectors', index=False)
    
    # Add formatting
    workbook = writer.book
    worksheet = writer.sheets['Summary']
    worksheet['A1'].font = Font(bold=True)
```

## Implementation Priority

1. **High Priority**: IEEPA comparison, Monte Carlo uncertainty, Plotly interactivity
2. **Medium Priority**: ARIMA forecasting, distributional analysis, sensitivity analysis
3. **Low Priority**: Network analysis, ML clustering, Streamlit dashboard

## Required Additional Libraries

```bash
pip install plotly statsmodels streamlit networkx openpyxl
```
