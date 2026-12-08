import pandas as pd
from pathlib import Path

# File paths
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "Data" / "Input"
OUTPUT_DIR = BASE_DIR / "Data" / "Output"
required_columns = ["Name", "Age", "City", "Salary"]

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
        return None

    if 1 <= choice <= len(excel_files):
        file_path = excel_files[choice - 1]
        print("Selected file:", file_path.name)
        return file_path

    print("Invalid choice!")
    return None

def validate_columns(df):
    missing_columns = []

    for column in required_columns:
        if column not in df.columns:
            missing_columns.append(column)

    if missing_columns:
        print("Missing required columns:", ", ".join(missing_columns))
        return False
    return True


def read_excel(file_path, header=0):
    try:
        df = pd.read_excel(file_path, header=header)
    except Exception as e:
        print("Error reading Excel file:", e)
        return None

    return df


def clean_data(df):
    original_rows = len(df)

    # Count and remove duplicate rows
    duplicates_count = int(df.duplicated().sum())
    df = df.drop_duplicates()

    # Count missing values before filling them
    missing_values = df.isnull().sum()
    total_missing = int(missing_values.sum())

    # Fill missing values
    average_age = df["Age"].mean()
    df["Age"] = df["Age"].fillna(average_age)
    df["City"] = df["City"].fillna("Unknown")
    df["Salary"] = df["Salary"].astype("string")
    df["Salary"] = df["Salary"].fillna("Unknown")
    if df.isnull().sum().sum() > 0:
        print("Warning: Missing values still exist!")

    report = {
        "original_rows": original_rows,
        "duplicates_removed": duplicates_count,
        "missing_values_found": total_missing,
        "rows_removed": original_rows - len(df),
        "final_rows": len(df),
    }

    return df, report


def main():
    excel_files = find_excel_files()

    if not excel_files:
        print("No Excel files found in Input folder!")
        return

    show_files(excel_files)
    file_path = select_file(excel_files)

    if file_path is None:
        return

    header = select_header()
    df = read_excel(file_path, header=header)

    if df is None:
        return

    if not validate_columns(df):
        return

    cleaned_df, report = clean_data(df)

    print("\nMissing values after cleaning:")
    print(cleaned_df.isnull().sum())

    print("\nData after cleaning:")
    print(cleaned_df)

    # Save the cleaned file
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIR / f"{file_path.stem}_cleaned.xlsx"

    try:
        cleaned_df.to_excel(output_file, index=False)
    except Exception as e:
        print("Error saving Excel file:", e)
        return

    print("\nCleaning completed!")
    print("Saved to:", output_file)

    print("\n========== CLEANING REPORT ==========")
    print(f"Original rows: {report['original_rows']}")
    print(f"Duplicates removed: {report['duplicates_removed']}")
    print(f"Missing values found: {report['missing_values_found']}")
    print(f"Rows removed: {report['rows_removed']}")
    print(f"Final rows: {report['final_rows']}")
    print("=====================================")

def select_header():
    while True:
        try:
            header = int(input("Enter header row number: ")) - 1

            if header < 0:
                print("Header row must be at least 1!")
                continue

            return header

        except ValueError:
            print("Please enter a valid number!")

if __name__ == "__main__":
    main()
    
