# 🌍 Climate Change Analytics Dashboard

An interactive data visualization dashboard built with **Streamlit** and **Plotly** to explore global climate change trends, environmental indicators, and extreme weather patterns.

---

## 📌 Overview

This dashboard allows users to interactively analyze climate data across multiple countries and years. It provides time-series trend analysis, correlation heatmaps, and demographic impact visualizations using a real-world Kaggle climate dataset.

---

## 🚀 Features

- **Time-Series Analysis** — Track climate variables like Temperature, CO₂ Emissions, Sea Level Rise, Rainfall, Renewable Energy, and Forest Area over time
- **Correlation Heatmap** — Explore relationships between all numeric climate variables
- **Forest Area vs Extreme Weather** — Scatter plot with OLS regression trendline to analyze environmental impact
- **Population vs Extreme Weather** — Dual-axis line chart comparing demographic growth against extreme weather event frequency
- **Dynamic Filters** — Filter by country and year range via the sidebar
- **KPI Metrics** — Live key insights including averages, top country, and total extreme events

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Core language |
| Streamlit | Web dashboard framework |
| Plotly Express | Interactive charts |
| Plotly Graph Objects | Custom dual-axis charts |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | OLS trendline support |
| Statsmodels | Regression backend for Plotly |

---

## 📂 Project Structure

```
climate-change-analytics-dashboard/
├── app.py                      # Main dashboard application
├── climate_change_dataset.csv  # Dataset (Kaggle Climate Dataset)
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/GourabBhagabati/climate-change-analytics-dashboard.git
cd climate-change-analytics-dashboard
```

**2. Install dependencies**
```bash
pip install streamlit pandas plotly numpy scikit-learn statsmodels
```

**3. Run the dashboard**
```bash
streamlit run app.py
```

**4. Open in browser**
```
http://localhost:8501
```

---

## 📊 Dataset

- **Source:** Kaggle Climate Change Dataset
- **Variables included:**
  - Average Temperature (°C)
  - CO₂ Emissions (Tons/Capita)
  - Sea Level Rise (mm)
  - Rainfall (mm)
  - Renewable Energy (%)
  - Forest Area (%)
  - Extreme Weather Events
  - Population

---

## 📸 Dashboard Preview

![Dashboard Preview](screenshot.png)

---

## 🔍 How to Use

1. Use the **sidebar** to select countries (2–4 recommended) and a year range
2. Use the **variable dropdown** to switch between climate indicators
3. Navigate between tabs:
   - 📈 **Time-Series Trends** — View trends over time per country
   - 🔥 **Correlation Analysis** — Identify relationships between variables
   - 🌪 **Extreme Weather & Demographics** — Analyze environmental and population impact

---

## ⚠️ Notes

- Selecting more than **4 countries** in the time-series tab will reduce chart readability
- Missing values are handled using **forward fill** followed by **dropna**
- The OLS trendline in the scatter plot requires `statsmodels` to be installed

---

## 👤 Author

**Gourab Bhagabati**
[GitHub](https://github.com/GourabBhagabati)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).