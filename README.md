# Airbnb Prices in European Cities

## Project Overview

This project explores Airbnb listing prices across European cities and examines how listing characteristics and destination-related factors are associated with price.

## Research Question

What factors are associated with Airbnb listing prices across European cities?

## Datasets

The analysis uses two public datasets:

- [Airbnb Prices in European Cities](https://www.kaggle.com/datasets/thedevastator/airbnb-prices-in-european-cities)
- [European Tour Destinations Dataset](https://www.kaggle.com/datasets/faizadani/european-tour-destinations-dataset/data)

The datasets are not included in this repository. Download them from their original sources before running the notebook.

## Analysis

The notebook covers data preparation, cleaning, exploratory data analysis, visualizations, and an initial attempt at regression modelling.

The analysis examines Airbnb prices (`realSum`) in relation to listing characteristics, host and guest indicators, location measures, and destination information.

## Main Observations

The exploratory analysis indicates positive associations between price and variables such as the number of bedrooms, guest capacity, and attraction and restaurant indices. These are associations observed in the data, not evidence of causation.

## Tools

- Python
- pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- scikit-learn

## Repository Contents

- `analysis.ipynb` — the project notebook.

## Running the Notebook

1. Download both datasets from the sources linked above.
2. Prepare the merged dataset using the structure expected by the notebook.
3. Place the merged CSV file in the notebook's working directory.
4. Install the required Python libraries and run the notebook.

Note: The notebook currently expects a file named `merged_final22.csv`. The data files are not stored in this repository.