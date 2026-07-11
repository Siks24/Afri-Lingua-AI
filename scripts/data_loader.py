from pathlib import Path
import pandas as pd

class YorubaDatasetLoader:

    def __init__(self, dataset_root="../datasets/yoruba/raw"):
        self.dataset_root = Path(dataset_root)

    def load_csv(self, filename):
        return pd.read_csv(filename)

    def load_excel(self, filename):
        return pd.read_excel(filename)