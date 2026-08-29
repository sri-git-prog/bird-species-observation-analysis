"""
Bird Species Observation Analysis - Stage 1: Data Cleaning & Preprocessing
Combines Forest and Grassland monitoring data across all 11 admin units
into a single, cleaned dataset.
"""
import pandas as pd
import numpy as np

SHEETS = ['ANTI', 'CATO', 'CHOH', 'GWMP', 'HAFE', 'MANA', 'MONO', 'NACE', 'PRWI', 'ROCR', 'WOTR']

def load_all_sheets(filepath, habitat_label):
    """Read every admin-unit sheet from one workbook and stack them into one DataFrame."""
    frames = []
    for sheet in SHEETS:
        df = pd.read_excel(filepath, sheet_name=sheet)
        if len(df) == 0:
            continue  # skip empty sheets (several Grassland units have no data)
        df['Habitat_File'] = habitat_label  # track which source file this came from
        frames.append(df)
    return pd.concat(frames, ignore_index=True)

# --- Step 1: Load both files ---
forest = load_all_sheets('/mnt/user-data/uploads/Bird_Monitoring_Data_FOREST.XLSX', 'Forest')
grassland = load_all_sheets('/mnt/user-data/uploads/Bird_Monitoring_Data_GRASSLAND.XLSX', 'Grassland')

# --- Step 2: Align mismatched column names before combining ---
# Forest uses 'NPSTaxonCode', Grassland uses 'TaxonCode' for the same concept -> unify
grassland = grassland.rename(columns={'TaxonCode': 'NPSTaxonCode'})

# --- Step 3: Combine into a single dataset ---
df = pd.concat([forest, grassland], ignore_index=True)
print(f"Combined dataset shape before cleaning: {df.shape}")

# --- Step 4: Remove exact duplicate rows ---
before = len(df)
df = df.drop_duplicates()
print(f"Removed {before - len(df)} exact duplicate rows")

# --- Step 5: Fix data types ---
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df['Year'] = df['Year'].astype('Int64')
df['Visit'] = df['Visit'].astype('Int64')

# Start_Time / End_Time: standardize to time-only strings for consistency
for col in ['Start_Time', 'End_Time']:
    df[col] = pd.to_datetime(df[col].astype(str), errors='coerce').dt.time

# --- Step 6: Standardize text columns (strip whitespace, consistent casing) ---
text_cols = df.select_dtypes(include='object').columns
for col in text_cols:
    df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

# --- Step 7: Handle missing values ---
# Site_Name / Previously_Obs are structurally only present in one habitat file -> leave as NaN, document it
# Sex: some observations couldn't determine sex -> fill with 'Undetermined' for consistency
df['Sex'] = df['Sex'].fillna('Undetermined')
# Distance: missing distance readings -> fill with 'Not Recorded' rather than dropping the row
df['Distance'] = df['Distance'].fillna('Not Recorded')

# --- Step 8: Add helper columns for analysis ---
df['Month'] = df['Date'].dt.month
df['Season'] = df['Month'].map({12: 'Winter', 1: 'Winter', 2: 'Winter',
                                  3: 'Spring', 4: 'Spring', 5: 'Spring',
                                  6: 'Summer', 7: 'Summer', 8: 'Summer',
                                  9: 'Fall', 10: 'Fall', 11: 'Fall'})

print(f"\nFinal cleaned dataset shape: {df.shape}")
print(f"\nRemaining missing values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")

# --- Step 9: Save cleaned data ---
df.to_csv('/home/claude/bird_project/cleaned_bird_data.csv', index=False)
print("\nSaved cleaned dataset to cleaned_bird_data.csv")
