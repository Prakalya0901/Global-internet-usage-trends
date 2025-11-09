import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load your World Bank CSV file
df = pd.read_csv(r"C:\Users\Hp\Downloads\World_bank\73892d45-e574-4d0d-94b8-5a5fc7e26da8_Data.csv", skiprows=4)

# Show available columns
print("Columns in CSV:\n", df.columns.tolist())

# Detect country columns dynamically
country_col = None
code_col = None
for col in df.columns:
    if "Country" in col and "Name" in col:
        country_col = col
    elif "Country" in col and "Code" in col:
        code_col = col

if not country_col:
    country_col = df.columns[0]
if not code_col:
    code_col = df.columns[1]

print(f"\nUsing columns -> Country: '{country_col}', Code: '{code_col}'")

# Drop extra columns
cols_to_drop = [c for c in ['Indicator Name', 'Indicator Code'] if c in df.columns]
df = df.drop(columns=cols_to_drop, errors='ignore')

# Convert wide years into long format
df = df.melt(id_vars=[country_col, code_col], var_name='Year', value_name='Internet_Users_Percent')

# Extract only valid 4-digit years
df['Year'] = df['Year'].astype(str).str.extract(r'(\d{4})')
df = df.dropna(subset=['Year'])
df['Year'] = df['Year'].astype(int)

# Replace '..' with NaN and convert to float
df['Internet_Users_Percent'] = df['Internet_Users_Percent'].replace('..', np.nan)
df['Internet_Users_Percent'] = pd.to_numeric(df['Internet_Users_Percent'], errors='coerce')

# Drop rows with missing numeric values
df = df.dropna(subset=['Internet_Users_Percent'])

# Save cleaned data
df.to_csv("Cleaned_Global_Internet_Usage.csv", index=False)
print("\n✅ Cleaned data saved as Cleaned_Global_Internet_Usage.csv")
print(df.head())

# Plot internet usage trend for selected countries
countries = ['India', 'China', 'United States', 'Brazil', 'United Kingdom']
subset = df[df[country_col].isin(countries)]

plt.figure(figsize=(10,6))
for country in countries:
    country_data = subset[subset[country_col] == country]
    plt.plot(country_data['Year'], country_data['Internet_Users_Percent'], label=country)

plt.title("Global Internet Usage Trends (World Bank ICT Data)")
plt.xlabel("Year")
plt.ylabel("Internet Users (% of Population)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
