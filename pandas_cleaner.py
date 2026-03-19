import pandas as pd
import time


def duplicate(data):
    print('Removing the duplicates...')
    time.sleep(2)
    data = data.drop_duplicates()
    return data.reset_index(drop=True)


def clean_data(data):
    print("Cleaning the data...")
    time.sleep(2)
    num_cols = data.select_dtypes(include=['int64', 'float64']).columns
    for col in num_cols:
        percent = data[col].isna().sum() * 100 / len(data)
        if percent > 60:
            data = data.drop(columns=col)
        elif percent > 0 and percent < 60:
            data[col] = data[col].fillna(data[col].median())

    valid_rows = []
    for i in range(len(data)):
        if not data.iloc[i].isna().any():
            valid_rows.append(i)
    data = data.iloc[valid_rows]
    return data.reset_index(drop=True)


file_name = input("Enter the csv file: ")

try:
    data = pd.read_csv(file_name)
    data = duplicate(data)
    print("Preview of dataset after duplicate removal: ")
    time.sleep(2)
    print(data)

    data = clean_data(data)
    print("preview of dataset after data cleaning: ")
    time.sleep(2)
    print(data)

except Exception as e:
    print(e)