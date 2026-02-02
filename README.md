# Earth Data Explorer 🌍📊

## Project Overview
Earth Data Explorer is a scientific data analysis project focused on exploring and analyzing Earth observation data provided by NASA. The project retrieves near-surface air temperature data from the NASA POWER API and performs a basic exploratory analysis to identify monthly average temperature patterns for a given geographic location.

This project was developed as an introductory scientific computing and data analysis pipeline using Python, with an emphasis on reproducibility, clarity, and scientific reasoning.

---

## Scientific Motivation
Understanding seasonal variations in near-surface air temperature is fundamental in climate science and Earth system studies. Monthly average temperature analysis allows researchers to observe seasonal patterns, identify anomalies, and support broader climate-related investigations.

The goal of this project is to demonstrate how publicly available NASA Earth data can be programmatically accessed, processed, and analyzed using simple yet robust scientific methods.

---

## Research Question
**How does the monthly average near-surface air temperature vary throughout the year for a specific geographic location?**

---

## Data Source
The data used in this project is obtained from the **NASA POWER (Prediction Of Worldwide Energy Resources) API**.

- Provider: NASA
- Dataset: Near-Surface Air Temperature (T2M)
- Temporal Resolution: Daily
- Aggregation: Monthly averages
- Data Access: REST API

Official source: NASA POWER Project

---

## Methodology
1. **Data Retrieval**
   - Temperature data is fetched programmatically using HTTP requests to the NASA POWER API.
   - The data is returned in JSON format.

2. **Data Processing**
   - Daily temperature values are converted into a structured pandas DataFrame.
   - Dates are parsed and set as a time index.

3. **Analysis**
   - Monthly mean temperatures are calculated using time-series resampling.
   - Basic statistical aggregation is applied.

4. **Visualization**
   - A line plot is generated to visualize monthly average temperature variation.

---

## Project Structure
```
earth-data-explorer
│
├── src/
│   ├── main.py            # Entry point of the application
│   ├── nasa_client.py     # Handles NASA POWER API requests
│   └── analysis.py        # Data processing and scientific analysis
│
├── README.md
├── requirements.txt
└── .gitignore

```

---

## Technologies Used
- Python 3
- requests
- pandas
- numpy
- matplotlib
- NASA POWER API

---

## How to Run the Project

### 1. Clone the repository
```bash
git clone <repository-url>
cd earth-data-explorer
```
2. Create a virtual environment
```python -m venv .venv```

3. Activate the virtual environment

Windows
```bash 
.venv\Scripts\activate
```
Linux / macOS
```bash 
source .venv/bin/activate
```

4. Install dependencies
```bash
pip install -r requirements.txt
```

6. Run the analysis
```bash
python src/main.py
```


---

## Results
The analysis produces a visualization of monthly average near-surface air temperature for the selected location. The results show a clear seasonal pattern, with temperature variations consistent with expected climatic behavior.

This confirms that the data processing and aggregation pipeline is functioning correctly and that NASA POWER data can be effectively used for basic climate analysis.

---

## Limitations
- The analysis is limited to a single variable (air temperature)
- Only one geographic location is analyzed
- Long-term climate trends and anomalies are not considered
- No statistical significance testing is performed

---

## Future Work
Possible extensions of this project include:
- Comparing multiple geographic locations
- Analyzing multiple years to observe long-term trends
- Incorporating additional variables such as precipitation or solar radiation
- Performing anomaly detection and variability analysis
- Exporting results to CSV or scientific report formats

---

## Academic and Educational Context
This project was developed for learning purposes in scientific programming and data analysis, with inspiration from Earth science research workflows commonly used in space and climate research institutions.

---

## Author
**Luiz Henrique Pereira Caldas**  
Computer Science Undergraduate Student  

**Interest Areas**
- Scientific Computing  
- Data Analysis  
- Earth Observation  
- Space Research
