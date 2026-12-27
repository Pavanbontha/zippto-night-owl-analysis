# Zippto Night Owl — Data Analyst Project

## Project Overview

An end-to-end data analysis of Zippto's midnight-to-4 AM grocery delivery service. This project evaluates delivery performance, customer behaviour, city-level unit economics, and the impact of a free-delivery experiment.

## Business Problem

Zippto launched midnight-to-4 AM delivery across four cities. The business needs to understand whether night delivery is operationally efficient and financially sustainable, and whether free delivery improves customer activity.

## Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SciPy
- Jupyter Notebook
- GitHub

## Dataset Files

- `orders.zip` — Compressed order-level dataset. Extract it to obtain `orders.csv`.
- `customers.csv` — Customer information.
- `stores.csv` — Store information.
- `riders.csv` — Rider information.
- `experiment_assignment.csv` — Free-delivery experiment assignments.
- `cost_rider_by_hour.csv` — Rider cost by hour.
- `cost_sheet.json` — Business cost assumptions.

## Data Cleaning and Methodology

- Standardised mixed UTC and IST timestamps into IST.
- Normalised inconsistent city names.
- Excluded test orders and non-delivered orders from delivered-order analysis.
- Identified and removed 3,461 duplicate delivered rows.
- Analysed day versus night performance.
- Calculated revenue, operating costs, and contribution margin.
- Evaluated the free-delivery experiment using customer-level metrics and statistical testing.

## Key Findings

- Total unique delivered orders: **316,981**
- Night order share: **9.26%**
- Night gross AOV: **₹475.08**
- Day gross AOV: **₹576.04**
- Night on-time delivery: **80.31%**
- Day on-time delivery: **66.55%**
- Night refund rate: **4.63%**
- Day refund rate: **2.77%**
- Night contribution per order: **−₹22.78**
- Day contribution per order: **₹97.17**
- Night repeat customer rate: **85.72%**

## Free-Delivery Experiment

The free-delivery group generated 0.7467 night orders per assigned user compared with 0.6501 in the control group, representing a **14.85% lift**.

However, contribution per order was lower in the free-delivery group. The analysis recommends further targeted testing before expanding the offer.

## How to Run the Analysis

1. Download or clone this repository.
2. Extract `orders.zip` in the project folder to obtain `orders.csv`.
3. Install the required Python libraries:

   ```bash
   pip install pandas numpy matplotlib seaborn scipy jupyter
   ```

4. Open `zippto_analysis.ipynb` using Jupyter Notebook or VS Code.
5. Run the notebook cells in order.

## Project Deliverables

- Analysis notebook: `zippto_analysis.ipynb`
- Supporting datasets and cost files
- CFO memo: [View the CFO Report](https://drive.google.com/file/d/1uG0v-lrKv5uyEg6offMk9hSDGDI8JzlQ/view?usp=sharing)

## Business Recommendation

Avoid expanding blanket free delivery immediately. Conduct targeted experiments by city and customer segment, monitor contribution per assigned user, and investigate the higher night refund rate.

---

**Project:** Zippto Night Owl

**Role:** Data Analyst (Gen AI)

**Focus:** Data Cleaning, Exploratory Data Analysis, Unit Economics, Experiment Analysis, and Business Recommendations
