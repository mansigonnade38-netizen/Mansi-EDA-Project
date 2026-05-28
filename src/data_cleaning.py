def check_missing_values(df):
    print("\nMissing Values:")
    print(df.isnull().sum())

def remove_duplicates(df):
    df.drop_duplicates(inplace=True)
    print("\nDuplicates Removed")

def dataset_info(df):
    print("\nDataset Info:")
    print(df.info())