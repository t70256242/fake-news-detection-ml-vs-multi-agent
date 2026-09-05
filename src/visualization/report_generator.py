from pathlib import Path


class ReportGenerator:

    @staticmethod
    def markdown(path,
                 comparison,
                 ranking):

        with open(path,
                  "w",
                  encoding="utf-8") as report:

            report.write("# Dataset Selection Report\n\n")

            report.write("## Dataset Comparison\n\n")

            report.write(
                comparison.to_markdown(index=False)
            )

            report.write("\n\n")

            report.write("## Dataset Ranking\n\n")

            report.write(
                ranking.to_markdown(index=False)
            )

            report.write("\n\n")

            best = ranking.iloc[0]["Dataset"]

            report.write(
                f"### Selected Dataset\n\n"
            )

            report.write(
                f"**{best}** obtained the highest score "
                "and is selected for the remaining experiments."
            )

        print("Markdown report generated.")
        