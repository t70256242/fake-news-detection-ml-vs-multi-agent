
from pathlib import Path
import matplotlib.pyplot as plt
from IPython.display import display
from PIL import Image


class DatasetPlots:

    @staticmethod
    def class_distribution(df, dataset_name, save_path):

        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)

        counts = df["label"].value_counts()

        plt.figure(figsize=(6, 4))

        plt.bar(counts.index, counts.values)

        plt.title(f"{dataset_name} Class Distribution")
        plt.xlabel("Class")
        plt.ylabel("Articles")

        plt.tight_layout()

        plt.savefig(save_path, dpi=300, bbox_inches="tight")

        print(f"Saved: {save_path.resolve()}")

        plt.close()

        display(Image.open(save_path))

    @staticmethod
    def article_length_distribution(df, dataset_name, save_path):

        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)

        lengths = df["text"].astype(str).str.split().apply(len)

        plt.figure(figsize=(8, 5))

        plt.hist(lengths, bins=50)

        plt.title(f"{dataset_name} Article Length Distribution")
        plt.xlabel("Words")
        plt.ylabel("Articles")

        plt.tight_layout()

        plt.savefig(save_path, dpi=300, bbox_inches="tight")

        print(f"Saved: {save_path.resolve()}")

        plt.close()

        display(Image.open(save_path))

    @staticmethod
    def comparison_bar(df, x, y, title, save_path):

        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)

        plt.figure(figsize=(7, 4))

        plt.bar(df[x], df[y])

        plt.title(title)

        plt.tight_layout()

        plt.savefig(save_path, dpi=300, bbox_inches="tight")

        print(f"Saved: {save_path.resolve()}")

        plt.close()

        display(Image.open(save_path))
