
# 📊 Data Visualization Dashboard

## Project Overview

Data Visualization Dashboard is a Python-based web application that allows users to upload datasets, analyze information and create interactive visualizations.

## Features

- CSV and Excel file upload
- Dataset preview
- Statistical analysis
- Missing value detection
- Bar charts
- Line charts
- Pie charts
- Scatter plots
- Data filtering
- Downloadable charts
- Downloadable datasets
- SQLite database integration
- Visualization history
- Modern user interface

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- SQLite
- HTML and CSS

## Project Structure

```text
Data_Visualization_Dashboard/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── assets/
│   └── style.css
├── data/
│   └── sample_dataset.csv
└── database/
```

## Installation

1. Clone the repository.

2. Create virtual environment:

```bash
py -m venv venv
```

3. Activate environment:

```bash
venv\Scripts\activate
```

4. Install libraries:

```bash
py -m pip install -r requirements.txt
```

5. Run application:

```bash
py -m streamlit run app.py
```

## Database

SQLite is used to store visualization history.

## Author

Dharani

## Purpose

Created as an Artificial Intelligence and Machine Learning internship project.
