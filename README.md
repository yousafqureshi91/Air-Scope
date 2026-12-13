# AirScope 🌍
### Big Data Analytics System for Air Quality Monitoring and Pollution Trend Analysis

**Tagline:** Turning Air Quality Data into Actionable Insights.

## 1. Project Overview

AirScope is a Big Data Analytics project that analyzes air pollution data to identify pollution trends, compare air quality across different countries and cities, and present meaningful insights through interactive visualizations.

The system uses Python, Pandas, NumPy, Apache Spark, and Streamlit to process and analyze large-scale air quality data.

## 2. Project Objectives

- Analyze large-scale air quality datasets.
- Clean and preprocess raw pollution data.
- Perform distributed data processing using Apache Spark.
- Identify pollution trends and patterns.
- Compare average PM2.5 levels across countries and cities.
- Visualize analytical results through charts.
- Evaluate Pandas and Spark processing performance.
- Develop an interactive dashboard.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data analysis |
| NumPy | Numerical calculations |
| Apache Spark (PySpark) | Big data processing |
| Streamlit | Interactive dashboard |
| Plotly | Interactive charts |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |

## 4. Dataset

The project uses World Bank South Asia PM2.5 data.

**Dataset information:**
- Total records: 11,196,391
- Total cities: 3,869
- Countries: 5
- Coverage: October 2018 – August 2026
- Main measurement: PM2.5 concentration

Countries included:
- Bangladesh
- Bhutan
- India
- Nepal
- Sri Lanka

The dataset contains model-based PM2.5 estimates, not direct measurements from monitoring stations.

## 5. Main Features

### Data Preprocessing
- Missing-value handling
- Duplicate checking
- Date conversion
- Invalid PM2.5 value filtering
- Cleaned dataset generation

### Big Data Processing
Apache Spark is used to process the cleaned dataset and calculate country-wise pollution statistics.

### Data Analytics
Pandas and NumPy are used to calculate averages, minimum and maximum values, statistical measures, and pollution trends.

### Data Visualization
The project includes four main visualizations:
1. Average PM2.5 by country
2. Monthly pollution trend
3. Top 10 most polluted cities
4. PM2.5 distribution

### Performance Evaluation
Pandas and Apache Spark are compared using execution time on the same local computer.

### Interactive Dashboard
The Streamlit dashboard provides:
- Total records, cities, and countries
- Average PM2.5 statistics
- Country selection filter
- Interactive charts and graphs

## 6. Performance Results

| Processing Method | Execution Time |
|---|---:|
| Pandas | 1.83 seconds |
| Apache Spark | 11.84 seconds |

In this local test, Pandas was faster because Spark introduced startup overhead. This result does not mean Spark is always slower; its advantages can become more significant with larger workloads and suitable distributed resources.

## 7. Project Structure

```text
AIr Scope/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── inspect_data.py
│   ├── preprocessing.py
│   ├── sparktest.py
│   ├── sparkprocessing.py
│   ├── sparkanalytics.py
│   ├── sparkperformance.py
│   └── visualization.py
│
├── dashboard/
│   ├── app.py
│   └── test_app.py
│
├── reports/
│   └── visualizations/
│
├── notebooks/
├── .venv/
└── README.md
```

## 8. Installation and Execution

### Requirements
- Python 3.12
- Java 17
- Git

### Install dependencies

```bash
pip install pandas numpy matplotlib seaborn pyspark streamlit plotly jupyter
```

### Run preprocessing

```bash
python src/preprocessing.py
```

### Run Spark processing

```bash
python src/sparkprocessing.py
```

### Run analytics

```bash
python src/sparkanalytics.py
```

### Generate visualizations

```bash
python src/visualization.py
```

### Run performance evaluation

```bash
python src/sparkperformance.py
```

### Launch dashboard

```bash
python -m streamlit run dashboard/app.py
```

**Note:** Run the scripts in the appropriate order. The raw and processed dataset files must be available in their respective folders.

## 9. Future Enhancements

- Add air quality datasets from more countries.
- Integrate real-time air quality monitoring.
- Include air quality forecasting.
- Improve dashboard filtering and reporting.
- Deploy the dashboard online.

## 10. Project Information

**Project Name:** AirScope  
**Category:** Big Data Analytics  
**Purpose:** Air Quality Monitoring and Pollution Trend Analysis

**Turning Air Quality Data into Actionable Insights.**

## Dashboard Preview

Here is a screenshot of the Air Scope interactive dashboard:

![Air Scope Dashboard](screenshots/dashboard SS.png)