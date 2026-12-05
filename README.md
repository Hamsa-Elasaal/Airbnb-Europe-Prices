# Airbnb Prices in European Cities

An exploratory data analysis project investigating Airbnb listing prices across selected European cities and how pricing relates to listing characteristics, guest ratings, and location-related factors.

## Project Overview

Airbnb prices can vary with the type and size of a listing, its guest ratings, and its location. This project explores these relationships using Airbnb listing data combined with information about European tourist destinations.

**Research question:**  
What listing, review, and location-related factors are associated with Airbnb prices across European cities?

## Data Sources

The project draws on two publicly available datasets:

1. [Airbnb Prices in European Cities](https://www.kaggle.com/datasets/thedevastator/airbnb-prices-in-european-cities)
2. [European Tour Destinations Dataset](https://www.kaggle.com/datasets/faizadani/european-tour-destinations-dataset/data)

The datasets are not included in this repository. The notebook currently reads a prepared, merged file named `merged_final22.csv`. Place that file in the repository's root directory before running the notebook.

> **Reproducibility note:** The current notebook expects the prepared merged CSV. The complete dataset-merging workflow is not documented as a standalone script, so downloading the two source datasets alone is not sufficient to reproduce the notebook from scratch.

## Analysis Workflow

The notebook includes the following exploratory steps:

- Inspecting the dataset structure, columns, and data types
- Cleaning selected values and standardizing inconsistent labels
- Reviewing missing values, duplicate records, and numerical distributions
- Exploring price patterns across room types and cities
- Examining guest satisfaction, cleanliness ratings, and location measures
- Visualizing geographic patterns and relationships between numerical variables
- Exploring correlations among selected listing and destination features
- An experimental regression section

The analysis uses `realSum` as the Airbnb price variable. Correlations and group-level differences are interpreted as associations, not causal effects.

## Tools & Libraries

- Python
- pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- SciPy
- statsmodels
- scikit-learn
- pywaffle

## Repository Structure

```text
airbnb-europe-prices/
├── analysis.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Hamsa-Elasaal/airbnb-europe-prices.git
cd airbnb-europe-prices
```

### 2. Create and activate a virtual environment

**Windows**

```bash
python -m venv .venv
.venv\\Scripts\\activate
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the prepared dataset

Place `merged_final22.csv` in the repository root, alongside `analysis.ipynb`.

The CSV is not tracked in Git because data files are excluded by `.gitignore`.

### 5. Run the notebook

Start Jupyter:

```bash
jupyter notebook
```

Open `analysis.ipynb` and run the cells in order.

## Notes & Limitations

- The notebook depends on a locally available `merged_final22.csv` file.
- The findings are exploratory and should not be interpreted as causal relationships.
- The regression section is experimental; its workflow and outputs should be validated before using it to make predictive-performance claims.
- Results may differ if a different version of the source data or merged file is used.

## Author

**Hamsa Elasaal**  
[GitHub Profile](https://github.com/Hamsa-Elasaal)
