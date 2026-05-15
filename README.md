# 🕵️ The Data Detective — Stolen Smart Lens Case
### Dashboard Project | Department of Data Science | 16th May 2026

---

## 📌 About This Project

This is a **Data Science Hackathon Dashboard** built for the event **"The Data Detective — The Stolen Smart Lens Case"** organized by the Department of Data Science.

The challenge: An AI-Powered Smart Lens prototype was stolen from the Advanced Computing Research Lab at 10:00 PM. Using real-world datasets, our team had to **analyze data, follow clues, and identify the culprit.**

> **Solve the Data. Crack the Case. Catch the Culprit.**

---

## 🛠️ Built With

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green?logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-purple?logo=plotly)

- **Python** — Core programming language
- **Streamlit** — Interactive dashboard framework
- **Pandas** — Data cleaning and merging
- **Plotly** — Charts and visualizations

---

## 📂 Project Structure

```
data-detective/
│
├── data_detective_dashboard.py   # Main Streamlit dashboard
│
├── data/
│   ├── employees.csv             # Suspect details and floor access
│   ├── access_logs.csv           # Keycard entry/exit records
│   ├── cctv_logs.csv             # Camera footage records
│   ├── alibi_statements.csv      # Suspect alibi statements
│   └── merged_final.csv          # Final cleaned and merged dataset
│
├── charts/
│   ├── chart1_suspicion.html     # Suspicion score bar chart
│   ├── chart2_timeline.html      # Room 302 access timeline
│   ├── chart3_alibi.html         # Alibi verification pie chart
│   └── chart4_heatmap.html       # Location access heatmap
│
└── README.md                     # You are here!
```

---

## ⚙️ How to Run

### Step 1 — Clone the Repository
```bash
git clone https://github.com/yourusername/data-detective.git
cd data-detective
```

### Step 2 — Install Dependencies
```bash
pip install streamlit pandas plotly openpyxl
```

### Step 3 — Run the Dashboard
```bash
streamlit run data_detective_dashboard.py
```

### Step 4 — Open in Browser
```
http://localhost:8501
```

### Step 5 — Upload Data
- Go to sidebar
- Upload `merged_final.csv`
- Dashboard auto populates! ✅

---

## 📊 Dashboard Features

| Feature | Description |
|---------|-------------|
| 📁 File Upload | Upload any CSV/Excel dataset from sidebar |
| 📈 KPI Cards | Total suspects, columns, fields at a glance |
| 🗂️ Data Table | Full interactive dataset view |
| 📊 Bar Chart | Compare any two columns visually |
| 📉 Histogram | Distribution of any numeric column |
| 📈 Line Chart | Trend analysis over time |
| 🌡️ Heatmap | Correlation between all variables |
| ⚠️ Data Quality | Missing values checker |
| 🕵️ Suspect Analysis | Auto ranks suspects by suspicion score |
| 🎯 Conclusion | Final culprit banner with evidence |

---

## 🔍 How We Solved The Case

### Step 1 — Filtered 3rd Floor Suspects
Only 5 out of 10 employees had 3rd floor access (where the lab is located)

### Step 2 — Checked Access Logs
Found Keycard KC-304 entered Room 302 at **21:52** — right in the crime window (21:50 - 22:10)

### Step 3 — Cross Referenced CCTV
CCTV Person A entered Room 302 at 21:52 wearing gloves, exited at 22:00 with a heavier bag

### Step 4 — Checked Alibis
KC-304 owner claimed to be in cafeteria at 21:45 — but keycard logs prove they were in Room 302 at 21:52

### Step 5 — Identified Culprit
```
KC-304 → Meera Joshi
Suspicion Score → 88/100
Alibi → FAILED ❌
```

---

## 🎯 Final Conclusion

```
🔍 THE CULPRIT IS: MEERA JOSHI

Evidence:
✅ Keycard KC-304 entered Room 302 at 21:52
✅ Crime window = 21:50 to 22:10 — exact match
✅ Alibi (cafeteria) contradicts keycard logs
✅ CCTV shows gloves + bag heavier after exit
✅ Highest suspicion score = 88/100
✅ No verified alibi witness
```

---

## 👥 Team Roles

| Role | Responsibility |
|------|---------------|
| 🧹 Data Cleaner & Merger | Fixed missing values, merged all 4 CSV files |
| 🔍 Data Analyst (EDA) | Explored data, found patterns, identified culprit |
| 📊 Data Visualizer | Created charts and visual evidence |
| 🖥️ Dashboard Builder | Built Streamlit dashboard, presented to judges |

---

## 📸 Dashboard Preview

```
🕵️ THE DATA DETECTIVE DASHBOARD
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
KPI → 10 Suspects | 5 with 3rd Floor Access | Culprit Found ✅

[Suspicion Score Bar Chart - Meera highest]
[Room 302 Timeline - Crime window highlighted]
[Alibi Pie Chart - Failed alibis shown]
[Location Heatmap - Suspicious patterns]

🔍 THE CULPRIT IS: MEERA JOSHI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 📚 Skills Used

- Exploratory Data Analysis (EDA)
- Data Cleaning and Merging
- Data Visualization
- Dashboard Building
- Cross referencing multiple datasets
- Pattern recognition in data

---

## 🏆 Event Details

| Detail | Info |
|--------|------|
| Event | The Data Detective — Stolen Smart Lens Case |
| Organized By | Department of Data Science |
| Date | 16th May 2026 |
| Venue | CL-14 |
| Duration | 6 Hours |
| Team Size | 4 Members |

---

## 📝 License

This project was built for educational and competition purposes.
Feel free to use this as a reference for your own data science projects!

---

<div align="center">

**Think Like a Data Scientist. Act Like a Detective.** 🕵️

*One Case. One Team. One Victory.* 🏆

</div>
