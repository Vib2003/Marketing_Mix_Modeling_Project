# Marketing Mix Modeling (MMM) Project

## Overview
This project applies Bayesian and classical regression methods to measure the impact of different marketing channels (TV, radio, newspaper) on sales. The goal is to provide actionable insights for optimizing marketing spend.

---

## Project Structure
- `Advertising.csv` : Dataset containing marketing channel spends and corresponding sales.
- `load_data.py` : Loads and previews the dataset.
- `explore_data.py` : Performs data cleaning, summary statistics, and visualizations.
- `build_model.py` : Builds regression models (classical OLS and Bayesian) to estimate channel contributions.
- `analyze_results.py` : Analyzes and visualizes the model output, showing channel impact and ROI.
- `requirements.txt` : Python dependencies needed to run the project.
- `README.md` : Project documentation.

---

## Tech Stack

- Python 3.10

- Pandas, NumPy

- Matplotlib, Seaborn

- Statsmodels, PyMC3 (for Bayesian regression)

- Jupyter Notebook (optional for interactive exploration)

---

## Step 1: Define / Prepare Dataset
- Collect or download the dataset (`Advertising.csv`).
- Ensure the table structure has rows as time periods and columns as marketing channels + sales.

---

## Step 2: Data Cleaning & Exploration
- Check for missing values and correct data types.
- Generate summary statistics.
- Visualize trends, correlations, and relationships using pairplots, histograms, or scatterplots.

---

## Step 3: Build Regression Models
- Use Python libraries such as `statsmodels` for classical regression.
- Optionally, use `PyMC3` for Bayesian regression.
- Model sales as a function of marketing channel spend.
- Capture contributions and uncertainties of each channel.

---

## Step 4: Analyze & Interpret Results
- Examine model coefficients to identify the impact of each marketing channel.
- Calculate confidence intervals or credible intervals.
- Determine incremental impact and ROI for each channel.
- Identify which channels drive the most sales and which have negligible effect.

---

## Step 5: Visualize Insights
- Create bar charts, line plots, or heatmaps for:
  - Channel contributions
  - ROI per channel
  - Optimized marketing spend recommendations

---

## Step 6: Summarize & Present Findings
- Combine analysis, charts, and recommendations into a coherent report.
- Highlight actionable insights for marketing spend allocation.
- Include both quantitative results and clear visualizations for easy interpretation.

---

## How to Run
Execute the scripts in order:

```bash
python load_data.py
python explore_data.py
python build_model.py
python analyze_results.py
```

---


## Insights

- TV and radio are significant drivers of sales.

- Newspaper spend shows negligible contribution.
 
- Recommendations provide an optimized allocation strategy for marketing budgets.

---



