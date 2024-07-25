import pandas as pd

file = input("Which file would you like to use? ")

def remove_rows(file):
    df = pd.read_csv(file)
    # Drop rows where 'IV' column is 2.0, 2.5, or 0.0001
    df = df[~df['IV'].isin([2.0, 2.5, 0.0001])]
    return df

df_cleaned = remove_rows(file)


