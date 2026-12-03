

import pandas as pd
import os
import glob

# 1. Ask user to enter folder path
folder_path = input("Enter the folder path containing CSV files: ").strip().strip('"')

# 2. Find all CSV files in the folder
csv_files = glob.glob(os.path.join(folder_path, "*.csv"))

# 3. Check if CSV files exist
if not csv_files:
    print("No CSV files found in the given folder.")

else:

    # 4. Create Excel file path
    output_file = os.path.join(
        folder_path,
        "All_CSV_Converted_Into_Sheets.xlsx"
    )

    # 5. Combine all CSV files into separate sheets
    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

        for file in csv_files:

            # Read CSV file
            df = pd.read_csv(file)

            # Get CSV file name without extension
            sheet_name = os.path.splitext(os.path.basename(file))[0]

            # Excel sheet name limit is 31 characters
            sheet_name = sheet_name[:31]

            # Write data into separate Excel sheet
            df.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False
            )

            print(f"{sheet_name} added successfully!")

    # 6. Final message
    print("\nAll CSV files converted successfully!")
    print("Excel file saved at:")
    print(output_file)
