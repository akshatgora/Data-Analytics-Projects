# Gurgaon Real Estate Market Analysis

**An Exploratory Data Analysis (EDA) project using Python to uncover property pricing trends, locality insights, and real estate market patterns across Gurgaon.**

---

## Project Overview

This project analyses residential property listings across Gurgaon to understand pricing patterns, compare localities, and identify factors associated with property prices.

Using Python and data visualisation libraries, the analysis explores property prices, BHK configurations, construction status, RERA approval, property types, and builder-level trends.

## Project Objectives

- Identify the costliest residential property in the dataset.
- Compare average property prices across localities.
- Find localities with the highest average price per square foot.
- Compare ready-to-move and under-construction properties.
- Examine price differences based on RERA approval.
- Analyse pricing trends across BHK configurations.
- Compare average prices across property types and builders.
- Explore the relationship between property area and pricing.

## Tools & Technologies

- **Python** – Data analysis
- **Pandas** – Data manipulation and cleaning
- **Matplotlib** – Data visualisation
- **Seaborn** – Statistical visualisation

## Dataset

The dataset contains residential property listings from Gurgaon, including information such as:

- Property price
- Area
- Price per square foot
- BHK configuration
- Locality
- Property type
- Construction status
- RERA approval
- Builder and society details

## Data Cleaning & Preparation

The following steps were performed:

- Standardised column names.
- Removed duplicate records.
- Converted numerical columns into appropriate data types.
- Cleaned categorical values.
- Standardised RERA approval information.
- Excluded invalid or missing essential numerical values.
- Restricted BHK comparisons to configurations between 1 and 10 to reduce the impact of unrealistic entries.

## Exploratory Data Analysis & Visualisations

### 1. Top 10 Localities by Average Property Price



### 2. Average Property Price by BHK Configuration



### 3. Relationship Between Property Area and Price



### 4. Average Property Price by Property Type



### 5. Average Property Price by Construction Status



### 6. Average Property Price by RERA Approval



### 7. Relationship Between Area and Price per Square Foot



## Key Findings

The analysis identified the following patterns in the dataset:

- A high-value residential listing was identified in Sector 42, Gurgaon.
- Baliawas recorded the highest average property price among localities meeting the minimum listing threshold.
- Sector 42 recorded the highest average price per square foot among qualifying localities.
- Ready-to-move properties showed a higher average listing price than under-construction properties.
- RERA-approved listings did not show a higher average listing price in this analysis.
- The 7 BHK configuration recorded the highest average listing price among the analysed 1–10 BHK configurations.

*Note: These findings describe patterns in the available listings and do not establish causation or actual property transaction values.*

## Project Structure

```text
04-Gurgaon-Real-Estate-Market-Analysis/
│
├── data.csv
├── main.py
├── README.md
│
└── visualizations/
    ├── 01_top_localities.png
    ├── 02_price_by_bhk.png
    ├── 03_area_vs_price.png
    ├── 04_price_by_property_type.png
    ├── 05_price_by_status.png
    ├── 06_price_by_rera.png
    └── 07_area_vs_rate.png
```

## How to Run This Project

1. Clone or download this repository.
2. Install the required Python libraries:

```bash
pip install pandas matplotlib seaborn
```

3. Ensure `data.csv` is in the same directory as `main.py`.
4. Run the analysis:

```bash
python main.py
```

The analysis results will be displayed in the terminal, and the visualizations will be saved in the `visualizations` folder.

---

**Project Category:** Data Analytics | Exploratory Data Analysis

**Author:** Akshat Gora

[GitHub](https://github.com/akshatgora)
