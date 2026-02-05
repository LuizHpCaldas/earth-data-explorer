# 🌍 Earth Data Explorer

Earth Data Explorer is a Python-based scientific data analysis tool that
retrieves and analyzes climate data from NASA's POWER API. It computes
monthly average temperatures, detects long-term trends, and visualizes
the results with easy configurability from the command line.

------------------------------------------------------------------------

## 🧠 Key Features

-   Fetches daily near-surface air temperature data from NASA POWER API\
-   Aggregates daily data into monthly averages\
-   Performs trend analysis using linear regression\
-   Produces clear and informative visualizations\
-   Accepts latitude, longitude, and time range via CLI

------------------------------------------------------------------------

## 🚀 Motivation

Understanding climate patterns requires reliable data and tools that can
process it efficiently. This project provides a reproducible way to
fetch, analyze, and visualize NASA climate data --- ideal for learning
scientific computing and data analysis.

------------------------------------------------------------------------

## 📁 Project Structure

earth-data-explorer/ 

├── src/ │ 

├── main.py │ 

├── nasa_client.py 

│ └── analysis.py 

├── .gitignore 

├── README.md 

├── requirements.txt 

└──LICENSE

------------------------------------------------------------------------

## 🛠️ Technologies

-   Python 3
-   requests
-   pandas
-   matplotlib
-   argparse

------------------------------------------------------------------------

## 💻 Installation

Clone the repository:

git clone https://github.com/LuizHpCaldas/earth-data-explorer.git cd
earth-data-explorer

Create and activate a virtual environment, then install dependencies:

pip install -r requirements.txt

------------------------------------------------------------------------

## ▶️ Usage

Example:

python src/main.py --lat -23.55 --lon -46.63 --start 2019 --end 2023

------------------------------------------------------------------------

## 📊 Output

-   Monthly average temperature table
-   Trend visualization
-   Scientific interpretation printed in terminal

------------------------------------------------------------------------

## 📄 License

MIT License
