# Birth Rate Analysis 👶📊

## Overview
This project explores and analyzes freely available data on births in the United States provided by the Centers for Disease Control (CDC). It focuses on data cleaning, outlier removal using robust sigma-clipping, and data visualization to uncover trends in birth rates over several decades.

## Key Features & Insights
* **Trend Analysis:** Visualizes the total number of births by year, revealing that male births consistently outnumber female births across decades.
* **Data Cleaning:** Implements robust sigma-clipping to remove outliers caused by missing values or mistyped dates.
* **Time-Series Insights:** * Analyzes birth frequencies by the day of the week, showing that births are slightly less common on weekends.
  * Tracks the average number of births by the specific day of the year to identify seasonal trends.

## Tech Stack
* Python
* Pandas (Data manipulation and time-series formatting)
* NumPy (Statistical filtering/sigma-clipping)
* Matplotlib & Seaborn (Data visualization)

## How to Run the Project
1. Clone this repository to your local machine.
2. Ensure you have the `births.csv` dataset in the root directory.
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt