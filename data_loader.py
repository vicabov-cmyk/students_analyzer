import pandas as pd

def load_data():
    df = pd.read_csv("data/students.csv", sep="\t")
    return df
def explore_data(df):
    print(df.head())
    print(df.tail())
    print(df.shape)
    print(df.dtypes)
    print(df.isnull().sum())
    print(df["group"].value_counts())
    print(df["age"].nunique())