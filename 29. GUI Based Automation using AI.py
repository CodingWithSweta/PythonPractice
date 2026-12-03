
import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import os

# Main Window
root = tk.Tk()
root.title("Dynamic Excel Data Cleaning Automation")
root.geometry("650x650")
root.resizable(False, False)

# Variables
input_file = tk.StringVar()
output_folder = tk.StringVar()

remove_duplicates = tk.BooleanVar()
remove_blank_rows = tk.BooleanVar()
remove_spaces = tk.BooleanVar()
title_case = tk.BooleanVar()


# Browse Input Excel File
def browse_input():
    file = filedialog.askopenfilename(
        title="Select Raw Excel File",
        filetypes=[
            ("Excel Files", "*.xlsx *.xls")
        ]
    )

    if file:
        input_file.set(file)


# Browse Output Folder
def browse_output():
    folder = filedialog.askdirectory(
        title="Select Output Folder"
    )

    if folder:
        output_folder.set(folder)


# Clean Excel Data
def clean_data():

    file_path = input_file.get()
    save_folder = output_folder.get()

    if not file_path:
        messagebox.showerror(
            "Error", "Please select an input Excel file."
        )
        return

    if not save_folder:
        messagebox.showerror(
            "Error", "Please select an output folder."
        )
        return

    if not any([
        remove_duplicates.get(),
        remove_blank_rows.get(),
        remove_spaces.get(),
        title_case.get()
    ]):
        messagebox.showwarning(
            "Warning",
            "Please select at least one cleaning option."
        )
        return

    try:
        # Read Excel File
        excel_data = pd.read_excel(
            file_path,
            sheet_name=None
        )

        cleaned_sheets = {}

        # Process Every Sheet
        for sheet_name, df in excel_data.items():

            # Remove Duplicate Rows
            if remove_duplicates.get():
                df = df.drop_duplicates()

            # Remove Completely Blank Rows
            if remove_blank_rows.get():
                df = df.dropna(how="all")

            # Identify Text Columns
            text_columns = df.select_dtypes(
                include=["object", "string"]
            ).columns

            # Remove Leading and Trailing Spaces
            if remove_spaces.get():
                for col in text_columns:
                    df[col] = df[col].apply(
                        lambda x: x.strip()
                        if isinstance(x, str)
                        else x
                    )

            # Convert Text into Title Case
            if title_case.get():
                for col in text_columns:
                    df[col] = df[col].apply(
                        lambda x: x.title()
                        if isinstance(x, str)
                        else x
                    )

            cleaned_sheets[sheet_name] = df

        # Output File Name
        output_file = os.path.join(
            save_folder,
            "Cleaned_Data.xlsx"
        )

        # Export Cleaned Excel File
        with pd.ExcelWriter(
            output_file,
            engine="openpyxl"
        ) as writer:

            for sheet_name, df in cleaned_sheets.items():
                df.to_excel(
                    writer,
                    sheet_name=sheet_name,
                    index=False
                )

        messagebox.showinfo(
            "Success",
            f"Data cleaned successfully!\n\nSaved Location:\n{output_file}"
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            f"Something went wrong:\n{str(e)}"
        )


# Reset File Paths
def reset_paths():
    input_file.set("")
    output_folder.set("")


# Reset Checkboxes
def reset_checkboxes():
    remove_duplicates.set(False)
    remove_blank_rows.set(False)
    remove_spaces.set(False)
    title_case.set(False)


# ---------------- GUI DESIGN ----------------

# Heading
heading = tk.Label(
    root,
    text="DYNAMIC DATA CLEANING AUTOMATION",
    font=("Arial", 16, "bold"),
    fg="blue"
)
heading.pack(pady=20)


# Input File Section
tk.Label(
    root,
    text="Select Raw Excel File:",
    font=("Arial", 11, "bold")
).pack(anchor="w", padx=40)

input_frame = tk.Frame(root)
input_frame.pack(fill="x", padx=40, pady=8)

tk.Entry(
    input_frame,
    textvariable=input_file,
    width=52
).pack(side="left")

tk.Button(
    input_frame,
    text="Browse",
    command=browse_input
).pack(side="right")


# Output Folder Section
tk.Label(
    root,
    text="Select Output Folder:",
    font=("Arial", 11, "bold")
).pack(anchor="w", padx=40, pady=(15, 0))

output_frame = tk.Frame(root)
output_frame.pack(fill="x", padx=40, pady=8)

tk.Entry(
    output_frame,
    textvariable=output_folder,
    width=52
).pack(side="left")

tk.Button(
    output_frame,
    text="Browse",
    command=browse_output
).pack(side="right")


# Cleaning Options
tk.Label(
    root,
    text="Select Data Cleaning Options:",
    font=("Arial", 12, "bold")
).pack(anchor="w", padx=40, pady=(25, 10))


options_frame = tk.Frame(root)
options_frame.pack(anchor="w", padx=55)


tk.Checkbutton(
    options_frame,
    text="Remove Duplicate Rows",
    variable=remove_duplicates,
    font=("Arial", 11)
).pack(anchor="w", pady=5)


tk.Checkbutton(
    options_frame,
    text="Remove Blank Rows",
    variable=remove_blank_rows,
    font=("Arial", 11)
).pack(anchor="w", pady=5)


tk.Checkbutton(
    options_frame,
    text="Remove Leading and Trailing Spaces",
    variable=remove_spaces,
    font=("Arial", 11)
).pack(anchor="w", pady=5)


tk.Checkbutton(
    options_frame,
    text="Convert Text into Title Case",
    variable=title_case,
    font=("Arial", 11)
).pack(anchor="w", pady=5)


# Buttons Section
button_frame = tk.Frame(root)
button_frame.pack(pady=40)


tk.Button(
    button_frame,
    text="CLEAN DATA",
    command=clean_data,
    bg="green",
    fg="white",
    font=("Arial", 11, "bold"),
    width=16,
    height=2
).grid(row=0, column=0, padx=8)


tk.Button(
    button_frame,
    text="RESET PATHS",
    command=reset_paths,
    bg="orange",
    fg="white",
    font=("Arial", 11, "bold"),
    width=16,
    height=2
).grid(row=0, column=1, padx=8)


tk.Button(
    button_frame,
    text="RESET CHECKBOXES",
    command=reset_checkboxes,
    bg="red",
    fg="white",
    font=("Arial", 10, "bold"),
    width=18,
    height=2
).grid(row=0, column=2, padx=8)


# Footer
tk.Label(
    root,
    text="Automated Excel Data Cleaning Tool | Python + Pandas",
    font=("Arial", 9),
    fg="gray"
).pack(side="bottom", pady=15)


# Run Application
root.mainloop()
