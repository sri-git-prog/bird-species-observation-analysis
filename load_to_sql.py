"""
Bird Species Observation Analysis - Stage 1.2: Load cleaned data into SQL
Stores the cleaned dataset in a SQLite database so it can be queried
for the Streamlit dashboard, as required by the project brief.
"""
import pandas as pd
import sqlite3

# --- Load the cleaned dataset from Stage 1 ---
df = pd.read_csv('/home/claude/bird_project/cleaned_bird_data.csv')

# --- Connect to (or create) a SQLite database file ---
conn = sqlite3.connect('/home/claude/bird_project/bird_observations.db')

# --- Write the DataFrame into a SQL table ---
df.to_sql('bird_observations', conn, if_exists='replace', index=False)

# --- Quick sanity check: query it back ---
check = pd.read_sql("SELECT COUNT(*) AS total_rows FROM bird_observations", conn)
print("Rows loaded into SQL table 'bird_observations':", check['total_rows'][0])

sample = pd.read_sql("SELECT Admin_Unit_Code, Common_Name, Date, Location_Type FROM bird_observations LIMIT 5", conn)
print("\nSample query result:")
print(sample)

conn.close()
print("\nSaved database to bird_observations.db")
