from pathlib import Path

import pandas as pd
from ucimlrepo import fetch_ucirepo


def main():
    print("Downloading AI4I 2020 dataset...")

    # Fetch dataset from UCI
    dataset = fetch_ucirepo(id=601)

    # Combine features and targets
    features = dataset.data.features
    targets = dataset.data.targets
    df = pd.concat([features, targets], axis=1)

    # Create raw data directory
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save original dataset
    output_file = output_dir / "ai4i2020_raw.csv"
    df.to_csv(output_file, index=False)

    # Display dataset information
    print("\nDataset downloaded successfully!")
    print("Shape:", df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 records:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nSaved to:", output_file.resolve())


if __name__ == "__main__":
    main()