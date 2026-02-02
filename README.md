# 🌍 Earth Data Explorer

Earth Data Explorer is a scientific software project designed to explore, analyze, and visualize Earth system data provided by NASA.  
The project focuses on transforming raw geophysical datasets into meaningful insights through computational analysis and visualization.

This repository is part of my academic development in **Computer Science with a focus on Scientific Computing and Data Analysis**.

---

## 🔬 Scientific Motivation

Understanding climate and environmental patterns requires access to reliable datasets and reproducible computational methods.  
NASA provides high-quality open Earth observation data, but transforming these datasets into actionable knowledge requires:

- data preprocessing
- statistical aggregation
- temporal analysis
- clear visualization

This project addresses these challenges by providing a simple yet extensible scientific analysis pipeline.

---

## ❓ Research Question

> How does the monthly average surface temperature vary throughout the year for a given geographic location?

This question can later be extended to:
- comparisons between regions
- long-term climate trends
- correlation with solar radiation or other variables

---

## 🛰️ Data Source

- **NASA POWER Project**
- Provider: NASA Langley Research Center (LaRC)
- API: NASA POWER API
- Variable used in the current version:
  - `T2M` — Near-Surface Air Temperature at 2 meters (°C)

The NASA POWER dataset is widely used in climate, renewable energy, and environmental research.

---

## 🧪 Methodology

1. **Data Acquisition**
   - Daily temperature data is retrieved from the NASA POWER API for a given latitude and longitude.

2. **Data Processing**
   - Raw JSON data is converted into a structured pandas DataFrame.
   - Dates are parsed and indexed as time series.

3. **Temporal Aggregation**
   - Daily values are resampled to compute **monthly mean temperature**.

4. **Visualization**
   - Monthly averages are visualized using scientific plotting techniques.

---

## 🧠 Computational Stack

- **Python 3.11**
- Libraries:
  - `requests` — API communication
  - `pandas` — data manipulation and time-series analysis
  - `numpy` — numerical operations
  - `matplotlib` — scientific visualization

---

## 📁 Project Structure

earth-data-explorer/
│
├── src/
│ ├── main.py # Entry point
│ ├── nasa_client.py # NASA API client
│ └── analysis.py # Scientific analysis and plotting
│
├── notebooks/
│ └── exploration.ipynb
│
└── README.md


---

## ▶️ How to Run

1. Create and activate a virtual environment
2. Install dependencies:
   ```bash
   pip install requests pandas numpy matplotlib
