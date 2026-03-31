# 1) import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/5year_all_india_mandi_data.csv')

# 2) data exploration
print("Dataset Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())
print("\nDataset Info:")
print(df.info())
print("\nStatistical Summary:")
print(df.describe())

# 3) average modal price
print("\n=== PRICE ANALYSIS ===")
print("Average Modal Price:", f"₹{df['modal_price'].mean():.2f}")
print("Median Modal Price:", f"₹{df['modal_price'].median():.2f}")

# 4) average price by commodity
print("\nAverage Modal Price by Commodity:")
print(df.groupby('commodity')['modal_price'].mean().sort_values(ascending=False))

# 5) average price by state
print("\nAverage Modal Price by State:")
print(df.groupby('state')['modal_price'].mean().sort_values(ascending=False))

# 6) price distribution
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.hist(df['modal_price'], bins=50, color='skyblue', edgecolor='black')
plt.title('Modal Price Distribution')
plt.xlabel('Price (₹)')
plt.ylabel('Frequency')

plt.subplot(1, 2, 2)
plt.hist(df['price_spread_pct'], bins=50, color='lightcoral', edgecolor='black')
plt.title('Price Spread % Distribution')
plt.xlabel('Price Spread %')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('price_distribution.png')
plt.show()

# 7) top commodities by arrival
print("\n=== TOP COMMODITIES ===")
print("Top 10 Commodities by Total Arrival (Tonnes):")
print(df.groupby('commodity')['arrival_tonnes'].sum().sort_values(ascending=False).head(10))

# 8) price volatility analysis
print("\n=== VOLATILITY ANALYSIS ===")
print("Volatility Distribution:")
print(df['volatility'].value_counts())

# 9) top 5 highest priced items
print("\n=== TOP PRICED COMMODITIES ===")
print("Top 5 Highest Modal Price (Average):")
print(df.groupby('commodity')['modal_price'].mean().nlargest(5))

# 10) year-on-year price change
print("\n=== PRICE TRENDS ===")
print("Average YoY Price Change:")
print(df.groupby('year')['price_yoy_change'].mean())


