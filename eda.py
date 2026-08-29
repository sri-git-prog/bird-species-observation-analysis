"""
Bird Species Observation Analysis - Stage 2: Exploratory Data Analysis (EDA)
"""
import pandas as pd
import sqlite3

conn = sqlite3.connect('bird_observations.db')
df = pd.read_sql("SELECT * FROM bird_observations", conn)

print("=" * 60)
print("1. DATASET OVERVIEW")
print("=" * 60)
print(f"Total observations: {len(df)}")
print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
print(f"Admin units covered: {df['Admin_Unit_Code'].nunique()} -> {sorted(df['Admin_Unit_Code'].unique())}")
print(f"Unique species observed: {df['Common_Name'].nunique()}")

print("\n" + "=" * 60)
print("2. OBSERVATIONS BY HABITAT TYPE")
print("=" * 60)
print(df['Location_Type'].value_counts())

print("\n" + "=" * 60)
print("3. TOP 10 MOST COMMONLY OBSERVED SPECIES")
print("=" * 60)
print(df['Common_Name'].value_counts().head(10))

print("\n" + "=" * 60)
print("4. SPECIES RICHNESS BY ADMIN UNIT (unique species per park)")
print("=" * 60)
print(df.groupby('Admin_Unit_Code')['Common_Name'].nunique().sort_values(ascending=False))

print("\n" + "=" * 60)
print("5. SPECIES RICHNESS BY HABITAT (Forest vs Grassland)")
print("=" * 60)
print(df.groupby('Location_Type')['Common_Name'].nunique())

print("\n" + "=" * 60)
print("6. OBSERVATIONS BY SEASON")
print("=" * 60)
print(df['Season'].value_counts())

print("\n" + "=" * 60)
print("7. CONSERVATION STATUS FLAGS")
print("=" * 60)
print("PIF Watchlist species observations:", df['PIF_Watchlist_Status'].sum())
print("Regional Stewardship species observations:", df['Regional_Stewardship_Status'].sum())

print("\n" + "=" * 60)
print("8. TEMPERATURE & HUMIDITY DURING OBSERVATIONS (basic stats)")
print("=" * 60)
print(df[['Temperature', 'Humidity']].describe())

print("\n" + "=" * 60)
print("9. SEX DISTRIBUTION OF OBSERVATIONS")
print("=" * 60)
print(df['Sex'].value_counts())

print("\n" + "=" * 60)
print("10. FLYOVER OBSERVATIONS (birds seen flying over vs actually in the plot)")
print("=" * 60)
print(df['Flyover_Observed'].value_counts())

conn.close()
