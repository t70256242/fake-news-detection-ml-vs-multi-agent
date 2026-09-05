from pathlib import Path


class DatasetReport:

    @staticmethod
    def write(path: Path, comparison_df):

        with open(path, "w", encoding="utf-8") as report:

            report.write("# Dataset Selection Report\n\n")

            report.write("## Candidate Datasets\n\n")

            report.write(comparison_df.to_markdown(index=False))

            report.write("\n\n")

            report.write("## Selection Justification\n\n")

            report.write(
                "The selected dataset was chosen based on dataset size, "
                "class balance, data quality, article completeness, "
                "and suitability for NLP classification."
            )

        print("Dataset report generated.")
        