# Airbnb Prices in European Cities

An exploratory data analysis project investigating Airbnb listing prices across 10 European cities and how pricing relates to listing characteristics, guest ratings, location, and destination-level tourism context.

## Research question

What listing, review, and location-related factors are associated with Airbnb prices across European cities?

## Data sources

1. [Airbnb Prices in European Cities — Kaggle](https://www.kaggle.com/datasets/thedevastator/airbnb-prices-in-european-cities)
2. [European Tour Destinations Dataset — Kaggle](https://www.kaggle.com/datasets/faizadani/european-tour-destinations-dataset)

The Airbnb source contains 20 CSV files: weekday and weekend samples for each of 10 cities. The destination dataset provides city-level context such as country, region, tourism estimates, cost of living, language, and cultural information.

**The source datasets are not committed to this repository.** Download them from Kaggle and place the files locally as described below. The generated merged file is also excluded from Git.

## Rebuilding the merged dataset

The original notebook expects `merged_final22.csv`, but the original merge operation was not preserved. The repository now includes `prepare_data.py` to make the preparation reproducible.

### 1. Download the source data

Download and extract both Kaggle datasets.

Arrange the files in this structure (the destination CSV filename can be different; pass its actual path in the command):

```text
airbnb-europe-prices/
├── data/
│   ├── airbnb/
│   │   ├── amsterdam_weekdays.csv
│   │   ├── amsterdam_weekends.csv
│   │   ├── athens_weekdays.csv
│   │   ├── athens_weekends.csv
│   │   └── ... remaining city/day files
│   └── european_tour_destinations.csv
├── prepare_data.py
├── analysis.ipynb
└── requirements.txt
```

The Airbnb folder should contain all 20 city/day CSV files.

### 2. Install dependencies

```bash
python -m venv .venv
```

**Windows**
```bash
.venv\\Scripts\\activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install the project requirements:

```bash
pip install -r requirements.txt
```

### 3. Generate `merged_final22.csv`

Run from the repository root:

```bash
python prepare_data.py --airbnb-dir data/airbnb --destinations data/european_tour_destinations.csv
```

The script:
- Reads and concatenates the weekday/weekend files.
- Derives `city` and `day_type` from each source filename.
- Normalizes city/destination names and enriches each listing with destination-level attributes.
- Validates that the destination lookup is unique and preserves every Airbnb listing with a left join. Unmatched destination cities are reported.
- Preserves the tourism column names expected by the current notebook.
- Writes `merged_final22.csv` to the repository root.

If a city cannot be matched, the script reports it and preserves the listing rows with missing destination-level fields. It does not invent destination data. If the tourism dataset has duplicate destination names, it also stops for review.

### 4. Run the analysis

```bash
jupyter notebook
```

Open `analysis.ipynb` and run the cells in order.

## Analysis workflow

The notebook covers:
- Dataset structure, data types, and descriptive statistics
- Data cleaning and standardization
- Missing values, duplicates, and numerical distributions
- Price patterns by room type, city, and weekday/weekend
- Guest satisfaction, cleanliness, and location measures
- Geographic visualization and correlation analysis
- An experimental regression section

The main price field is `realSum`, which represents the total accommodation price for two people over two nights in the source Airbnb data. Findings are exploratory associations, not causal effects.

## Repository structure

```text
airbnb-europe-prices/
├── analysis.ipynb
├── prepare_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Data limitations

The supplementary tourism dataset does not contain Amsterdam or Budapest, so destination-level attributes are missing for those cities after the left join. This is an explicit source limitation, not a reason to remove Airbnb listings. The destination description field also contains missing values in the source dataset. The modelling section therefore uses listing-level predictors and does not depend on destination metadata.

## Reproducibility note

The new preparation script documents a transparent reconstruction of the missing workflow. Because the original merged CSV and original merge code are unavailable, the reconstructed output cannot be claimed to be byte-for-byte identical to the historical `merged_final22.csv`. The script validates row preservation and city matching so that the rebuilt dataset can be checked before analysis.

## Author

**Hamsa Elasaal**  
[GitHub Profile](https://github.com/Hamsa-Elasaal)
