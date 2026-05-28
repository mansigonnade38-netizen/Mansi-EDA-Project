import pandas as pd

def load_dataset(path):
    df = pd.read_csv(path)

    print("\nDataset Loaded Successfully")
    print("Shape:", df.shape)

    return df