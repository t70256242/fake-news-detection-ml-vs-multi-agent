from pathlib import Path

from wordcloud import WordCloud

import matplotlib.pyplot as plt

from IPython.display import display
from PIL import Image


class WordCloudPlot:

    @staticmethod
    def generate(df,
                 label,
                 save_path):

        save_path = Path(save_path)

        save_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        text = " ".join(

            df[df["label"] == label]["text"]

            .astype(str)

            .tolist()

        )

        wc = WordCloud(

            width=1200,

            height=600,

            background_color="white"

        ).generate(text)

        plt.figure(figsize=(14,7))

        plt.imshow(wc)

        plt.axis("off")

        plt.tight_layout()

        plt.savefig(save_path,dpi=300)

        plt.close()

        print(f"Saved {save_path}")

        display(Image.open(save_path))
        