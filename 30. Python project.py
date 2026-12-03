
import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

import pandas as pd
import matplotlib.pyplot as plt

from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)


class DataAnalysisApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Corporate Data Analysis Tool")
        self.root.geometry("1250x850")
        self.root.minsize(1000, 700)

        # Application variables
        self.file_path = None
        self.df = None
        self.report_df = None
        self.figure = None
        self.canvas = None
        self.toolbar = None

        self.text_columns = []
        self.numeric_columns = []

        self.export_format = tk.StringVar(value="Excel")
        self.aggregation = tk.StringVar()
        self.group_column = tk.StringVar()
        self.value_column = tk.StringVar()
        self.chart_type = tk.StringVar()

        # Configure application
        self.setup_style()
        self.create_widgets()

    # -------------------------------------------------
    # STYLE
    # -------------------------------------------------

    def setup_style(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Title.TLabel",
            font=("Arial", 19, "bold"),
            foreground="#17365D"
        )

        style.configure(
            "Heading.TLabel",
            font=("Arial", 11, "bold")
        )

        style.configure(
            "TButton",
            font=("Arial", 10),
            padding=7
        )

        style.configure(
            "Treeview",
            font=("Arial", 10),
            rowheight=27
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

    # -------------------------------------------------
    # MAIN GUI
    # -------------------------------------------------

    def create_widgets(self):

        main_frame = ttk.Frame(self.root, padding=12)
        main_frame.pack(fill="both", expand=True)

        # Application title
        title = ttk.Label(
            main_frame,
            text="CORPORATE DATA ANALYSIS TOOL",
            style="Title.TLabel"
        )

        title.pack(pady=(0, 15))

        # File selection section
        file_frame = ttk.LabelFrame(
            main_frame,
            text="1. File Selection & Reading",
            padding=10
        )

        file_frame.pack(fill="x", pady=5)

        self.file_entry = ttk.Entry(
            file_frame,
            font=("Arial", 10)
        )

        self.file_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5
        )

        ttk.Button(
            file_frame,
            text="Browse File",
            command=self.browse_file
        ).pack(side="left", padx=5)

        ttk.Button(
            file_frame,
            text="Read Data",
            command=self.read_data
        ).pack(side="left", padx=5)

        # Dataset information
        info_frame = ttk.LabelFrame(
            main_frame,
            text="2. Dataset Information",
            padding=10
        )

        info_frame.pack(fill="x", pady=5)

        self.info_label = ttk.Label(
            info_frame,
            text="Please select and read a dataset.",
            font=("Arial", 10)
        )

        self.info_label.pack(anchor="w")

        self.columns_label = ttk.Label(
            info_frame,
            text="Column Headings: None",
            wraplength=1100,
            font=("Arial", 10)
        )

        self.columns_label.pack(anchor="w", pady=5)

        self.detection_label = ttk.Label(
            info_frame,
            text="Text Columns: None | Numeric Columns: None",
            wraplength=1100,
            font=("Arial", 9)
        )

        self.detection_label.pack(anchor="w")

        # Notebook tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(
            fill="both",
            expand=True,
            pady=10
        )

        self.report_tab = ttk.Frame(self.notebook, padding=10)
        self.chart_tab = ttk.Frame(self.notebook, padding=10)

        self.notebook.add(
            self.report_tab,
            text="Report Builder"
        )

        self.notebook.add(
            self.chart_tab,
            text="Chart Builder"
        )

        self.create_report_tab()
        self.create_chart_tab()

        # Status bar
        self.status_label = ttk.Label(
            main_frame,
            text="Ready",
            relief="sunken",
            anchor="w"
        )

        self.status_label.pack(fill="x", pady=(5, 0))

    # -------------------------------------------------
    # REPORT BUILDER
    # -------------------------------------------------

    def create_report_tab(self):

        control_frame = ttk.LabelFrame(
            self.report_tab,
            text="Interactive Report Builder",
            padding=10
        )

        control_frame.pack(fill="x", pady=5)

        # Group By
        ttk.Label(
            control_frame,
            text="Group By Column:"
        ).grid(row=0, column=0, padx=5, pady=8, sticky="w")

        self.group_dropdown = ttk.Combobox(
            control_frame,
            textvariable=self.group_column,
            state="readonly",
            width=22
        )

        self.group_dropdown.grid(
            row=0, column=1, padx=5, pady=8
        )

        # Aggregation
        ttk.Label(
            control_frame,
            text="Aggregation:"
        ).grid(row=0, column=2, padx=5, pady=8)

        self.aggregation_dropdown = ttk.Combobox(
            control_frame,
            textvariable=self.aggregation,
            state="readonly",
            values=[
                "sum",
                "mean",
                "average",
                "max",
                "min",
                "count",
                "median"
            ],
            width=18
        )

        self.aggregation_dropdown.grid(
            row=0, column=3, padx=5, pady=8
        )

        # Value Column
        ttk.Label(
            control_frame,
            text="Value Column:"
        ).grid(row=1, column=0, padx=5, pady=8)

        self.value_dropdown = ttk.Combobox(
            control_frame,
            textvariable=self.value_column,
            state="readonly",
            width=22
        )

        self.value_dropdown.grid(
            row=1, column=1, padx=5, pady=8
        )

        # Preview report button
        ttk.Button(
            control_frame,
            text="Preview Report",
            command=self.preview_report
        ).grid(row=1, column=2, padx=10, pady=8)

        # Export format
        self.export_dropdown = ttk.Combobox(
            control_frame,
            textvariable=self.export_format,
            state="readonly",
            values=["Excel", "CSV"],
            width=12
        )

        self.export_dropdown.grid(
            row=1, column=3, padx=5, pady=8
        )

        ttk.Button(
            control_frame,
            text="Export Report",
            command=self.export_report
        ).grid(row=1, column=4, padx=10, pady=8)

        # Report table
        table_frame = ttk.LabelFrame(
            self.report_tab,
            text="Report Preview",
            padding=5
        )

        table_frame.pack(
            fill="both",
            expand=True,
            pady=10
        )

        self.report_tree = ttk.Treeview(
            table_frame,
            show="headings"
        )

        vertical_scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.report_tree.yview
        )

        horizontal_scroll = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.report_tree.xview
        )

        self.report_tree.configure(
            yscrollcommand=vertical_scroll.set,
            xscrollcommand=horizontal_scroll.set
        )

        self.report_tree.grid(
            row=0, column=0, sticky="nsew"
        )

        vertical_scroll.grid(
            row=0, column=1, sticky="ns"
        )

        horizontal_scroll.grid(
            row=1, column=0, sticky="ew"
        )

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

    # -------------------------------------------------
    # CHART BUILDER
    # -------------------------------------------------

    def create_chart_tab(self):

        chart_control = ttk.LabelFrame(
            self.chart_tab,
            text="Chart Configuration",
            padding=10
        )

        chart_control.pack(fill="x", pady=5)

        ttk.Label(
            chart_control,
            text="Select Chart Type:"
        ).pack(side="left", padx=5)

        self.chart_dropdown = ttk.Combobox(
            chart_control,
            textvariable=self.chart_type,
            state="readonly",
            values=[
                "Bar Chart",
                "Column Chart",
                "Line Chart",
                "Pie Chart"
            ],
            width=20
        )

        self.chart_dropdown.pack(side="left", padx=5)

        ttk.Button(
            chart_control,
            text="Preview Chart",
            command=self.preview_chart
        ).pack(side="left", padx=10)

        ttk.Button(
            chart_control,
            text="Export Chart PNG",
            command=self.export_chart
        ).pack(side="left", padx=5)

        # Chart display area
        self.chart_frame = ttk.LabelFrame(
            self.chart_tab,
            text="Chart Preview",
            padding=10
        )

        self.chart_frame.pack(
            fill="both",
            expand=True,
            pady=10
        )

    # -------------------------------------------------
    # FILE SELECTION
    # -------------------------------------------------

    def browse_file(self):

        path = filedialog.askopenfilename(
            title="Select Dataset",
            filetypes=[
                ("Supported Files", "*.csv *.xlsx *.xls"),
                ("CSV Files", "*.csv"),
                ("Excel Files", "*.xlsx *.xls")
            ]
        )

        if path:

            self.file_path = path

            self.file_entry.delete(0, tk.END)
            self.file_entry.insert(0, path)

            self.df = None
            self.report_df = None

            self.clear_report_table()
            self.clear_chart()

            self.group_dropdown.set("")
            self.value_dropdown.set("")
            self.aggregation_dropdown.set("")

            self.info_label.config(
                text="File selected. Click Read Data."
            )

            self.columns_label.config(
                text="Column Headings: Not loaded"
            )

            self.detection_label.config(
                text="Column detection: Not performed"
            )

            self.status_label.config(
                text="File selected successfully."
            )

    # -------------------------------------------------
    # READ DATA
    # -------------------------------------------------

    def read_data(self):

        path = self.file_entry.get().strip()

        if not path:

            messagebox.showerror(
                "File Error",
                "Please select a file first."
            )

            return

        if not os.path.isfile(path):

            messagebox.showerror(
                "File Error",
                "The selected file does not exist."
            )

            return

        try:

            extension = os.path.splitext(path)[1].lower()

            if extension == ".csv":

                self.df = pd.read_csv(path)

            elif extension in [".xlsx", ".xls"]:

                self.df = pd.read_excel(path)

            else:

                messagebox.showerror(
                    "Format Error",
                    "Unsupported file format."
                )

                return

            if len(self.df.columns) == 0:

                raise ValueError("The file contains no columns.")

            # Remove old outputs
            self.report_df = None

            self.clear_report_table()
            self.clear_chart()

            # Display dataset information
            rows, columns = self.df.shape

            self.info_label.config(
                text=f"Total Rows: {rows:,}     "
                     f"Total Columns: {columns:,}"
            )

            self.columns_label.config(
                text="Column Headings: " +
                     ", ".join(map(str, self.df.columns))
            )

            # Detect columns
            self.detect_columns()

            self.status_label.config(
                text="Dataset loaded successfully."
            )

            messagebox.showinfo(
                "Success",
                "Dataset loaded successfully!"
            )

        except Exception as e:

            self.df = None

            messagebox.showerror(
                "Reading Error",
                str(e)
            )

    # -------------------------------------------------
    # DYNAMIC COLUMN DETECTION
    # -------------------------------------------------

    def detect_columns(self):

        self.text_columns = []
        self.numeric_columns = []

        for col in self.df.columns:

            series = self.df[col]

            # Native numeric columns
            if pd.api.types.is_numeric_dtype(series):

                self.numeric_columns.append(col)

            else:

                # Try converting numeric-looking text
                converted = pd.to_numeric(
                    series.astype("string").str.strip(),
                    errors="coerce"
                )

                non_empty = series.notna()

                # Classify as numeric if all non-empty
                # values can be converted to numbers.
                if (
                    non_empty.sum() > 0
                    and converted[non_empty].notna().all()
                ):

                    self.numeric_columns.append(col)

                else:

                    self.text_columns.append(col)

        # Update dropdowns
        self.group_dropdown["values"] = self.text_columns

        self.value_dropdown["values"] = self.numeric_columns

        self.group_dropdown.set("")
        self.value_dropdown.set("")

        self.aggregation_dropdown.set("")

        self.detection_label.config(
            text=f"Text Columns: {self.text_columns} | "
                 f"Numeric Columns: {self.numeric_columns}"
        )

    # -------------------------------------------------
    # REPORT TABLE RESET
    # -------------------------------------------------

    def clear_report_table(self):

        for item in self.report_tree.get_children():

            self.report_tree.delete(item)

        self.report_tree["columns"] = ()

    # -------------------------------------------------
    # REPORT PREVIEW
    # -------------------------------------------------

    def preview_report(self):

        if self.df is None:

            messagebox.showerror(
                "Data Error",
                "Please read the dataset first."
            )

            return

        group_col = self.group_column.get()
        agg = self.aggregation.get()
        value_col = self.value_column.get()

        if not group_col:

            messagebox.showerror(
                "Selection Error",
                "Please select Group By Column."
            )

            return

        if not agg:

            messagebox.showerror(
                "Selection Error",
                "Please select Aggregation Method."
            )

            return

        if not value_col:

            messagebox.showerror(
                "Selection Error",
                "Please select Value Column."
            )

            return

        try:

            # Create a working copy
            working_df = self.df[[group_col, value_col]].copy()

            # Convert numeric-looking text to numeric
            working_df[value_col] = pd.to_numeric(
                working_df[value_col],
                errors="coerce"
            )

            # Clean invalid numeric values
            working_df = working_df.dropna(
                subset=[group_col, value_col]
            )

            if working_df.empty:

                messagebox.showwarning(
                    "No Data",
                    "No valid records available for analysis."
                )

                return

            # Convert average to mean
            if agg == "average":

                agg = "mean"

            # Group and aggregate
            result = working_df.groupby(
                group_col,
                dropna=False
            )[value_col].agg(agg).reset_index()

            # Sort descending
            result = result.sort_values(
                by=value_col,
                ascending=False
            )

            result.reset_index(drop=True, inplace=True)

            # Store report
            self.report_df = result

            # Reset previous table
            self.clear_report_table()

            # Set table columns
            columns = list(result.columns)

            self.report_tree["columns"] = columns

            for col in columns:

                self.report_tree.heading(
                    col,
                    text=str(col)
                )

                self.report_tree.column(
                    col,
                    width=180,
                    anchor="center"
                )

            # Display result
            for _, row in result.iterrows():

                values = [
                    "" if pd.isna(value)
                    else str(value)
                    for value in row
                ]

                self.report_tree.insert(
                    "",
                    tk.END,
                    values=values
                )

            self.status_label.config(
                text=f"Report generated successfully. "
                     f"{len(result)} groups found."
            )

            # Update chart data availability
            self.clear_chart()

        except Exception as e:

            messagebox.showerror(
                "Report Error",
                str(e)
            )

    # -------------------------------------------------
    # EXPORT REPORT
    # -------------------------------------------------

    def export_report(self):

        if self.df is None:

            messagebox.showerror(
                "Data Error",
                "Please read a dataset first."
            )

            return

        if self.report_df is None:

            messagebox.showerror(
                "Report Error",
                "Please generate a report first."
            )

            return

        try:

            folder = os.path.dirname(self.file_path)

            base_name = os.path.splitext(
                os.path.basename(self.file_path)
            )[0]

            if self.export_format.get() == "Excel":

                output_path = os.path.join(
                    folder,
                    base_name + "_Analysis_Report.xlsx"
                )

                self.report_df.to_excel(
                    output_path,
                    index=False
                )

            elif self.export_format.get() == "CSV":

                output_path = os.path.join(
                    folder,
                    base_name + "_Analysis_Report.csv"
                )

                self.report_df.to_csv(
                    output_path,
                    index=False
                )

            else:

                raise ValueError("Invalid export format.")

            messagebox.showinfo(
                "Export Successful",
                f"Report saved successfully:\n{output_path}"
            )

            self.status_label.config(
                text="Report exported successfully."
            )

        except Exception as e:

            messagebox.showerror(
                "Export Error",
                str(e)
            )

    # -------------------------------------------------
    # CLEAR CHART
    # -------------------------------------------------

    def clear_chart(self):

        if self.canvas:

            self.canvas.get_tk_widget().destroy()
            self.canvas = None

        if self.toolbar:

            self.toolbar.destroy()
            self.toolbar = None

        if self.figure:

            plt.close(self.figure)
            self.figure = None

    # -------------------------------------------------
    # CHART PREVIEW
    # -------------------------------------------------

    def preview_chart(self):

        if self.report_df is None:

            messagebox.showerror(
                "Report Error",
                "Please generate a report first."
            )

            return

        chart = self.chart_type.get()

        if not chart:

            messagebox.showerror(
                "Selection Error",
                "Please select a chart type."
            )

            return

        try:

            self.clear_chart()

            group_col = self.report_df.columns[0]
            value_col = self.report_df.columns[1]

            labels = self.report_df[group_col].astype(str)
            values = self.report_df[value_col]

            self.figure, ax = plt.subplots(
                figsize=(9, 5),
                dpi=100
            )

            # Bar Chart
            if chart == "Bar Chart":

                ax.barh(labels, values)

                ax.set_xlabel(value_col)
                ax.set_ylabel(group_col)

                ax.invert_yaxis()

            # Column Chart
            elif chart == "Column Chart":

                ax.bar(labels, values)

                ax.set_xlabel(group_col)
                ax.set_ylabel(value_col)

                plt.setp(
                    ax.get_xticklabels(),
                    rotation=45,
                    ha="right"
                )

            # Line Chart
            elif chart == "Line Chart":

                ax.plot(
                    labels,
                    values,
                    marker="o"
                )

                ax.set_xlabel(group_col)
                ax.set_ylabel(value_col)

                plt.setp(
                    ax.get_xticklabels(),
                    rotation=45,
                    ha="right"
                )

            # Pie Chart
            elif chart == "Pie Chart":

                if (values < 0).any():

                    raise ValueError(
                        "Pie charts cannot display negative values."
                    )

                if values.sum() <= 0:

                    raise ValueError(
                        "Pie chart requires a positive total."
                    )

                ax.pie(
                    values,
                    labels=labels,
                    autopct="%1.1f%%",
                    startangle=90
                )

                ax.axis("equal")

            ax.set_title(
                f"{chart} - {value_col} by {group_col}"
            )

            if chart != "Pie Chart":

                ax.grid(
                    axis="y",
                    alpha=0.3
                )

            self.figure.tight_layout()

            # Display inside Tkinter
            self.canvas = FigureCanvasTkAgg(
                self.figure,
                master=self.chart_frame
            )

            self.canvas.draw()

            self.canvas.get_tk_widget().pack(
                fill="both",
                expand=True
            )

            # Matplotlib toolbar
            self.toolbar = NavigationToolbar2Tk(
                self.canvas,
                self.chart_frame
            )

            self.toolbar.update()

            self.status_label.config(
                text=f"{chart} generated successfully."
            )

        except Exception as e:

            self.clear_chart()

            messagebox.showerror(
                "Chart Error",
                str(e)
            )

    # -------------------------------------------------
    # EXPORT CHART
    # -------------------------------------------------

    def export_chart(self):

        if self.figure is None:

            messagebox.showerror(
                "Chart Error",
                "Please preview a chart first."
            )

            return

        try:

            folder = os.path.dirname(self.file_path)

            base_name = os.path.splitext(
                os.path.basename(self.file_path)
            )[0]

            chart_name = self.chart_type.get().replace(
                " ", "_"
            )

            output_path = os.path.join(
                folder,
                f"{base_name}_{chart_name}.png"
            )

            self.figure.savefig(
                output_path,
                dpi=300,
                bbox_inches="tight"
            )

            messagebox.showinfo(
                "Export Successful",
                f"Chart saved successfully:\n{output_path}"
            )

            self.status_label.config(
                text="Chart exported successfully."
            )

        except Exception as e:

            messagebox.showerror(
                "Chart Export Error",
                str(e)
            )


# -----------------------------------------------------
# APPLICATION ENTRY POINT
# -----------------------------------------------------

def main():

    root = tk.Tk()

    app = DataAnalysisApp(root)

    root.mainloop()


if __name__ == "__main__":

    main()
