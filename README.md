# Excel Data Cleaner

A Python tool for cleaning and processing Excel files using Pandas.

The program helps automate common data-cleaning tasks, including removing duplicates, handling missing values, and generating a cleaning report.

## Features

- Automatically finds `.xlsx` files in the Input folder.
- Allows users to select an Excel file.
- Supports custom header row selection.
- Validates required columns: `Name`, `Age`, `City`, `Salary`.
- Removes duplicate rows.
- Fills missing values:
  - `Age` — replaced with the column average.
  - `City` — replaced with `"Unknown"`.
  - `Salary` — replaced with `"Unknown"`.
- Displays missing values after cleaning.
- Generates a cleaning report.
- Saves cleaned files automatically in the Output folder.

## Screenshots

### 1. Original Data

Shows the original Excel file before cleaning, including missing values and duplicate rows.

![Original Data](screenshots/original_data.webp)

### 2. Program Execution

Shows the program running in the terminal and the cleaning report.

![Program Execution](screenshots/program_output.png)

### 3. Cleaned Data

Shows the resulting Excel file after the cleaning process.

![Cleaned Data](screenshots/cleaned_data.png)

## Project Structure

```text
excel-data-cleaner/
│
├── main.py
├── practice.py
├── functions_practice.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── screenshots/
│   ├── original_data.png
│   ├── program_output.png
│   └── cleaned_data.png
│
└── Data/
    ├── Input/
    └── Output/
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/teter38e/excel-data-cleaner.git
```

2. Navigate to the project folder:

```bash
cd excel-data-cleaner
```

3. Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## Usage

1. Place your `.xlsx` files inside the `Data/Input/` folder.
2. Run the program:

```bash
python main.py
```

3. Select an Excel file from the available list.
4. Enter the row number containing the column headers.
5. The program will clean the data and save the result in `Data/Output/`.

## Cleaning Report

After processing, the program displays:

- Original rows
- Duplicates removed
- Missing values found
- Rows removed
- Final rows

## Technologies

- Python
- Pandas
- OpenPyXL
- Git and GitHub

## Author

GitHub: https://github.com/teter38e