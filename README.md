# HCL Project 21: IPL Player Performance Dashboard

## 📌 Project Overview
An interactive analytics dashboard built in **Power BI Desktop** (supported by **Python** data cleaning/quality checks and **SQL** table/query operations) to explore IPL 2024 player profiles, playing roles, batting styles, and bowling styles using `cleaned_2024_players_details.csv` (261 player records).

---

## 🎯 Problem Statement & Objectives
* Analyze IPL 2024 player attributes (`playingRoles`, `battingStyles`, `bowlingStyles`) across 261 records.
* Ensure clean, validated data through Python data-quality checks and SQL table/query verification.
* Provide an interactive Power BI dashboard with role filtering, visual breakdowns, and a detailed player table.

---

## 🗂️ Dataset & Tech Stack
* **Raw & Cleaned Datasets:** `data/2024_players_details.csv` and `data/cleaned_2024_players_details.csv` (261 records)
* **Key Attributes:** Player `ID`, `Name` / `longName`, `playingRoles`, `battingStyles`, `bowlingStyles`
* **Python Scripts:** `python/clean_data.py`, `python/data_quality.py`, `python/player_analysis.py`
* **SQL Scripts:** `sql/create_tables.sql` (tables, views, and verification queries)
* **Visualization Tool:** Microsoft Power BI Desktop (`IPL_Player_Performance_Dashboard.pbix`)
* **Documentation:** Step-by-step screenshots (`1` to `14`, including `14_PowerBI_Final_Dashboard.png`) and project report

---

## 📊 Key Metrics (KPIs) & Insights
* **Total Players:** `Count of ID` across 261 IPL 2024 player records.
* **Role & Style Distribution:** Visual breakdown of players across `playingRoles`, `battingStyles` (such as `rhb` and `lhb`), and `bowlingStyles` (such as `ob`, `rm`, `sla`, `rf`, `lb`, etc.).
* **Interactive Filtering:** Dynamic cross-filtering via the `playingRoles` slicer and full record lookup in the Player Details table.

---

## 🔄 Workflow Summary
1. **Data Cleaning & Quality Check (Python):** Cleaned raw player data and verified row counts, missing/unmapped values, and duplicates (`clean_data.py`, `data_quality.py`, `player_analysis.py`).
2. **SQL Phase:** Created and verified required tables/views (`create_tables.sql`) and captured output screenshots.
3. **Power BI Dashboard:** Loaded `cleaned_2