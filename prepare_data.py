#!/usr/bin/env python
"""Rebuild merged_final22.csv from the two original project datasets.

Expected layout:
  data/
    airbnb/       # the 20 city/day CSV files from the Airbnb dataset
    destinations.csv  # European Tour Destinations CSV

Run:
  python prepare_data.py --airbnb-dir data/airbnb --destinations data/destinations.csv

The destination enrichment is a many-to-one left join on normalized
city/destination names. Airbnb listing rows are preserved even when a city has
no matching destination record; unmatched cities are reported, not fabricated.
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

import pandas as pd

AIRBNB_REQUIRED = {
    "realSum", "room_type", "room_shared", "room_private", "person_capacity",
    "host_is_superhost", "multi", "biz", "cleanliness_rating",
    "guest_satisfaction_overall", "bedrooms", "dist", "metro_dist",
    "attr_index", "attr_index_norm", "rest_index", "rest_index_norm", "lng", "lat",
}

TOUR_COLUMNS = {
    "Destination": "Destination",
    "Region": "Region",
    "Country": "Country",
    "Category": "Category",
    "Latitude": "Latitude",
    "Longitude": "Longitude",
    "Approximate Annual Tourists": "Approximate.Annual.Tourists",
    "Currency": "Currency",
    "Cost of Living": "Cost.of.Living",
    "Majority Religion": "Majority.Religion",
    "Language": "Language",
    "Cultural Significance": "Cultural.Significance",
    "Famous Foods": "Famous.Foods",
    "Best Time to Visit": "Best.Time.to.Visit",
    "Safety": "Safety",
}


def read_csv(path: Path) -> pd.DataFrame:
    for encoding in ("utf-8-sig", "latin1"):
        try:
            return pd.read_csv(path, encoding=encoding)
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Could not decode CSV: {path}")


def normalize_name(value: object) -> str:
    text = unicodedata.normalize("NFKD", str(value))
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.casefold().strip()
    text = re.sub(r"[^a-z0-9]+", "", text)
    return text


def load_airbnb_files(folder: Path) -> pd.DataFrame:
    files = sorted(
        list(folder.glob("*_weekdays.csv")) + list(folder.glob("*_weekends.csv"))
    )
    if not files:
        raise FileNotFoundError(
            f"No *_weekdays.csv or *_weekends.csv files found in {folder}"
        )
    if len(files) != 20:
        print(
            f"WARNING: found {len(files)} Airbnb files; the source collection "
            "normally contains 20 (10 cities × weekdays/weekends).",
            file=sys.stderr,
        )

    frames = []
    seen = set()
    for path in files:
        match = re.fullmatch(r"(.+)_(weekdays|weekends)", path.stem, flags=re.I)
        if not match:
            continue
        city = match.group(1).replace("_", " ").strip().lower()
        day_type = "weekday" if match.group(2).lower() == "weekdays" else "weekend"
        key = (city, day_type)
        if key in seen:
            raise ValueError(f"Duplicate city/day input: {path.name}")
        seen.add(key)

        frame = read_csv(path)
        frame.columns = [str(c).strip() for c in frame.columns]
        missing = AIRBNB_REQUIRED - set(frame.columns)
        if missing:
            raise ValueError(f"{path.name} is missing Airbnb columns: {sorted(missing)}")
        frame["city"] = city
        frame["day_type"] = day_type
        frames.append(frame)

    result = pd.concat(frames, ignore_index=True, sort=False)
    print(f"Loaded {len(files)} Airbnb files: {len(result):,} listing rows.")
    return result


def load_destinations(path: Path) -> pd.DataFrame:
    destinations = read_csv(path)
    destinations.columns = [str(c).strip() for c in destinations.columns]

    # Normalize common header variations while retaining a clear schema check.
    header_lookup = {re.sub(r"\s+", " ", c).strip().casefold(): c for c in destinations.columns}
    rename = {}
    for source_name, target_name in TOUR_COLUMNS.items():
        actual = header_lookup.get(source_name.casefold())
        if actual:
            rename[actual] = target_name
    destinations = destinations.rename(columns=rename)

    destination_col = "Destition" if "Destition" in destinations.columns else "Destination"
    if destination_col not in destinations.columns:
        raise ValueError(
            "Tourism CSV must contain a 'Destination' column. "
            f"Found: {destinations.columns.tolist()}"
        )
    destinations["_city_key"] = destinations[destination_col].map(normalize_name)
    duplicates = destinations.loc[
        destinations["_city_key"].duplicated(keep=False), destination_col
    ].dropna().unique()
    if len(duplicates):
        raise ValueError(
            "Destination names are not unique after normalization. Resolve these "
            f"before merging: {duplicates.tolist()}"
        )
    return destinations


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--airbnb-dir", type=Path, required=True)
    parser.add_argument("--destinations", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("merged_final22.csv"))
    args = parser.parse_args()

    if not args.airbnb_dir.is_dir():
        raise FileNotFoundError(f"Airbnb folder does not exist: {args.airbnb_dir}")
    if not args.destinations.is_file():
        raise FileNotFoundError(f"Tourism CSV does not exist: {args.destinations}")

    airbnb = load_airbnb_files(args.airbnb_dir)
    destinations = load_destinations(args.destinations)
    airbnb["_city_key"] = airbnb["city"].map(normalize_name)

    unmatched = sorted(
        set(airbnb.loc[~airbnb["_city_key"].isin(destinations["_city_key"]), "city"])
    )
    if unmatched:
        print(
            "WARNING: destination metadata is unavailable for these Airbnb cities: "
            f"{unmatched}. Their listing rows will be retained with missing "
            "destination-level fields.",
            file=sys.stderr,
        )

    merged = airbnb.merge(
        destinations,
        on="_city_key",
        how="left",
        validate="many_to_one",
        suffixes=("", "_destination"),
        indicator=True,
    )
    unmatched_rows = int((merged["_merge"] == "left_only").sum())
    print(f"Listings without destination metadata: {unmatched_rows:,}")
    if len(merged) != len(airbnb):
        raise RuntimeError(
            "The merge changed the number of Airbnb listing rows; inspect destination keys."
        )
    merged = merged.drop(columns=["_city_key", "_merge"])

    # The old merged export carried an index-like column named Unmed..0;
    # recreate it so the existing notebook's initial drop statement still runs.
    merged.insert(0, "Unmed..0", range(len(merged)))

    # Preserve the source tourism field names; the notebook standardizes them on load.
    merged.to_csv(args.output, index=False, encoding="utf-8-sig")
    print(f"Saved {args.output} with {len(merged):,} rows and {len(merged.columns)} columns.")
    print("Rows before/after merge:", len(airbnb), len(merged))
    print("Cities:", ", ".join(sorted(airbnb["city"].unique())))
    print("Unmatched destination cities:", ", ".join(unmatched) if unmatched else "None")


if __name__ == "__main__":
    main()
