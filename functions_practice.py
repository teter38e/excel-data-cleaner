from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "Data" / "Input"


def find_excel_files():
    excel_files = list(INPUT_DIR.glob("*.xlsx"))
    return excel_files

def show_files(excel_files):
    print("Available Excel files:")

    for i in range(len(excel_files)):
        print(f"{i + 1}. {excel_files[i].name}")

def select_file(excel_files):
    try:
        choice = int(input("Choose a file number: "))
    except ValueError:
        print("Please enter a valid number!")
        exit()

    if 1 <= choice <= len(excel_files):
        FILE_PATH = excel_files[choice - 1]
    else:
        print("Invalid choice!")
        exit()

    return FILE_PATH

def validate_columns(df):
    missing_columns = []
    for column in required_columns:
        if column not in df.columns:
                missing_columns.append(column)
    if missing_columns:
       print("Missing required columns:", ", ".join(missing_columns))
        
def read_excel(FILE_PATH):
    try:
        df = pd.read_excel(FILE_PATH)
    except Exception as e:
        print("Error reading Excel file:", e)
        exit()
    return df

def clean_data(df):
      print("\n\n\nOriginal rows:", len(df))
      original_rows = len(df)
      average_age = df["Age"].mean()
      
   
      # Remove duplicate rows
      duplicates_count = df.duplicated().sum()
      print("Duplicates found:", duplicates_count)
      df = df.drop_duplicates()
      df["Age"] = df["Age"].fillna(average_age)
      df["City"] = df["City"].fillna("Unknown")
      df["Salary"] = df["Salary"].astype("string")
      df["Salary"] = df["Salary"].fillna("Unknown")

      return df



required_columns = ["Name", "Age", "City", "Salary"]

df = read_excel(INPUT_DIR / "employees_global.xlsx")

cleaned_df = clean_data(df)

print(cleaned_df)
print("\nMissing values after cleaning:")
print(cleaned_df.isnull().sum())