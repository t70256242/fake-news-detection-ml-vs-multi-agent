import pandas as pd


class DataValidator:

    REQUIRED_COLUMNS = [
        "text",
        "label"
    ]

    @classmethod
    def validate(cls, df: pd.DataFrame):

        print("\nValidating Dataset...")

        # Check columns
        missing = []

        for column in cls.REQUIRED_COLUMNS:

            if column not in df.columns:

                missing.append(column)

        if missing:

            raise ValueError(
                f"Missing required columns: {missing}"
            )

        # Empty dataframe
        if df.empty:

            raise ValueError("Dataset is empty.")

        # Missing values
        missing_values = df.isnull().sum()

        print("\nMissing Values")

        print(missing_values)

        # Duplicate rows
        duplicates = df.duplicated().sum()

        print(f"\nDuplicate Rows: {duplicates}")

        # Class distribution
        print("\nClass Distribution")

        print(df["label"].value_counts())

        print("\nValidation Complete.\n")
        