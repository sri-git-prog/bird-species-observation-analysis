Bird Species Observation Analysis

An interactive Streamlit dashboard analyzing bird species observations across Forest and Grassland habitats in 11 U.S. National Park units, exploring how habitat type affects species diversity and sighting patterns.

Live App: https://bird-species-observation-analysis-cogex4vs7defukf5535bw6.streamlit.app/

Overview:
This project combines and analyzes bird monitoring data collected across two habitat types (Forest and Grassland) and 11 park administrative units. The goal is to understand species distribution, richness, and conservation status patterns to support habitat management and conservation decisions.

Dataset:
Source: Bird monitoring data across 11 National Park administrative units (ANTI, CATO, CHOH, GWMP, HAFE, MANA, MONO, NACE, PRWI, ROCR, WOTR).
Size: ~15,000 observations after cleaning, spanning 126 unique species.
Time period: Spring/Summer monitoring season, 2018.
Format: Originally 22 Excel sheets (11 parks x 2 habitat types), combined into a single dataset.

Tools & Tech Stack:
Python (pandas) – data cleaning, transformation, and combining multiple source sheets.
SQL (SQLite) – structured storage for the cleaned dataset.
Streamlit – interactive web dashboard.
Plotly – interactive charts and visualizations.

Process:
Data Cleaning: Combined 11 admin-unit sheets from two separate source files (Forest and Grassland). Reconciled mismatched column names between the two files (e.g. NPSTaxonCode vs TaxonCode), removed exact duplicate rows, and handled missing values in Sex and Distance fields with clear placeholder categories rather than dropping observations.
Data Storage: Loaded the cleaned dataset into a SQLite database for structured querying.
Exploratory Data Analysis: Investigated species richness by habitat and park, most commonly observed species, seasonal coverage, and conservation status (PIF Watchlist, Regional Stewardship).
Dashboard: Built an interactive Streamlit app with filters for habitat type, admin unit, and season, showing KPIs and six visualizations that update live based on selected filters.

Key Findings:
Forest and Grassland habitats showed surprisingly similar species richness (108 vs. 107 unique species).
One park (Monongahela/MONO) recorded notably more species than others, suggesting a larger monitoring effort or richer habitat there.
All observations were logged during a single Spring/Summer monitoring window; the dataset does not cover Fall/Winter activity.

This project was built with Claude as a working partner throughout the data cleaning, SQL modeling, and dashboard development process, used to speed up debugging, structure cleaning logic, and think through data modeling decisions such as reconciling mismatched columns across source files.

Files in This Repo:
app.py – Streamlit dashboard application.
bird_observations.db – SQLite database with the cleaned dataset.
requirements.txt – Python dependencies for deployment.

Running Locally:
pip install -r requirements.txt
streamlit run app.py
