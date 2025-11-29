import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import timedelta, datetime


def cobol_hours_to_timedelta(value: str) -> timedelta:
    """
    Convert COBOL-style HH.MM into a Python timedelta.
    The portion after the dot is *minutes*, not decimals.
    """
    value = value.strip()

    if "." not in value:
        raise ValueError("COBOL time must contain a decimal point, e.g., '5.32'.")

    hours_str, minutes_str = value.split(".")

    hours = int(hours_str)
    minutes = int(minutes_str)

    if not (0 <= minutes < 60):
        raise ValueError(f"Invalid minutes in COBOL time: {minutes}")

    return timedelta(hours=hours, minutes=minutes)


def timedelta_to_cobol_hhmm(td: timedelta) -> str:
    """
    Convert a timedelta back into COBOL HH.MM format.
    """
    total_minutes = int(td.total_seconds() // 60)
    hours, minutes = divmod(total_minutes, 60)
    return f"{hours}.{minutes:02d}"


class LeaveCalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Leave Hours Accumulation Calculator")
        self.root.geometry("700x600")
        self.root.resizable(True, True)

        self.create_widgets()

    def create_widgets(self):
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights for responsiveness
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # Title
        title_label = ttk.Label(
            main_frame,
            text="Leave Hours Accumulation Calculator",
            font=('Arial', 14, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Input fields section
        input_frame = ttk.LabelFrame(main_frame, text="Input Parameters", padding="10")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(1, weight=1)

        # Starting hours
        ttk.Label(input_frame, text="Starting Hours (HH.MM):").grid(
            row=0, column=0, sticky=tk.W, pady=5, padx=(0, 10)
        )
        self.starting_hours_var = tk.StringVar()
        self.starting_hours_entry = ttk.Entry(
            input_frame,
            textvariable=self.starting_hours_var,
            width=20
        )
        self.starting_hours_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)

        # As-of date
        ttk.Label(input_frame, text="As-of Date (MM/DD/YY):").grid(
            row=1, column=0, sticky=tk.W, pady=5, padx=(0, 10)
        )
        self.as_of_date_var = tk.StringVar()
        self.as_of_date_entry = ttk.Entry(
            input_frame,
            textvariable=self.as_of_date_var,
            width=20
        )
        self.as_of_date_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)

        # Leave hours per pay period
        ttk.Label(input_frame, text="Hours per Pay Period (HH.MM):").grid(
            row=2, column=0, sticky=tk.W, pady=5, padx=(0, 10)
        )
        self.hours_per_period_var = tk.StringVar()
        self.hours_per_period_entry = ttk.Entry(
            input_frame,
            textvariable=self.hours_per_period_var,
            width=20
        )
        self.hours_per_period_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)

        # Number of pay periods
        ttk.Label(input_frame, text="Number of Pay Periods:").grid(
            row=3, column=0, sticky=tk.W, pady=5, padx=(0, 10)
        )
        self.num_periods_var = tk.StringVar()
        self.num_periods_entry = ttk.Entry(
            input_frame,
            textvariable=self.num_periods_var,
            width=20
        )
        self.num_periods_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)

        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)

        # Calculate button
        self.calculate_btn = ttk.Button(
            button_frame,
            text="Calculate",
            command=self.calculate
        )
        self.calculate_btn.grid(row=0, column=0, padx=5)

        # Clear button
        self.clear_btn = ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_form
        )
        self.clear_btn.grid(row=0, column=1, padx=5)

        # Export button
        self.export_btn = ttk.Button(
            button_frame,
            text="Export",
            command=self.export_results
        )
        self.export_btn.grid(row=0, column=2, padx=5)

        # Exit button
        self.exit_btn = ttk.Button(
            button_frame,
            text="Exit",
            command=self.exit_application
        )
        self.exit_btn.grid(row=0, column=3, padx=5)

        # Results section
        results_frame = ttk.LabelFrame(main_frame, text="Results", padding="10")
        results_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)

        # Create treeview for results
        self.results_tree = ttk.Treeview(
            results_frame,
            columns=('Date', 'Leave Hours'),
            show='headings',
            height=15
        )
        self.results_tree.heading('Date', text='Date')
        self.results_tree.heading('Leave Hours', text='Leave Hours')
        self.results_tree.column('Date', width=150, anchor=tk.CENTER)
        self.results_tree.column('Leave Hours', width=150, anchor=tk.CENTER)

        # Scrollbar for results
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)

        self.results_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

    def validate_inputs(self):
        """Validate all input fields and return parsed values."""
        errors = []

        # Validate starting hours
        try:
            starting_hours = cobol_hours_to_timedelta(self.starting_hours_var.get())
        except Exception as e:
            errors.append(f"Starting Hours: {e}")
            starting_hours = None

        # Validate as-of date
        try:
            date_input = self.as_of_date_var.get().strip()
            if not date_input:
                raise ValueError("Date cannot be empty")
            as_of_date = datetime.strptime(date_input, "%m/%d/%y")
        except Exception as e:
            errors.append(f"As-of Date: Invalid date format. Use MM/DD/YY")
            as_of_date = None

        # Validate hours per period
        try:
            hours_per_period = cobol_hours_to_timedelta(self.hours_per_period_var.get())
        except Exception as e:
            errors.append(f"Hours per Pay Period: {e}")
            hours_per_period = None

        # Validate number of pay periods
        try:
            periods_input = self.num_periods_var.get().strip()
            if not periods_input:
                raise ValueError("Cannot be empty")
            num_periods = int(periods_input)
            if num_periods < 1:
                raise ValueError("Must be at least 1")
        except Exception as e:
            errors.append(f"Number of Pay Periods: {e}")
            num_periods = None

        if errors:
            messagebox.showerror("Input Validation Error", "\n".join(errors))
            return None

        return {
            'starting_hours': starting_hours,
            'as_of_date': as_of_date,
            'hours_per_period': hours_per_period,
            'num_periods': num_periods
        }

    def calculate(self):
        """Calculate and display leave hours projection."""
        # Validate inputs
        inputs = self.validate_inputs()
        if inputs is None:
            return

        # Clear previous results
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)

        # Calculate and display results
        current_date = inputs['as_of_date']
        current_hours = inputs['starting_hours']

        # Add starting point
        self.results_tree.insert(
            '',
            tk.END,
            values=(
                current_date.strftime('%m/%d/%Y'),
                timedelta_to_cobol_hhmm(current_hours)
            ),
            tags=('starting',)
        )

        # Calculate for each pay period (every 14 days)
        for period in range(1, inputs['num_periods'] + 1):
            current_date = current_date + timedelta(days=14)
            current_hours = current_hours + inputs['hours_per_period']

            self.results_tree.insert(
                '',
                tk.END,
                values=(
                    current_date.strftime('%m/%d/%Y'),
                    timedelta_to_cobol_hhmm(current_hours)
                )
            )

        # Highlight starting row
        self.results_tree.tag_configure('starting', background='lightblue')

    def clear_form(self):
        """Clear all input fields and results."""
        self.starting_hours_var.set("")
        self.as_of_date_var.set("")
        self.hours_per_period_var.set("")
        self.num_periods_var.set("")

        # Clear results
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)

        # Set focus to first field
        self.starting_hours_entry.focus()

    def export_results(self):
        """Export results to a text file."""
        # Check if there are results to export
        if not self.results_tree.get_children():
            messagebox.showwarning("No Results", "Please calculate results before exporting.")
            return

        # Open file dialog to choose save location
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Results As"
        )

        # If user cancelled, return
        if not filename:
            return

        try:
            with open(filename, 'w') as f:
                f.write("LEAVE HOURS PROJECTION\n")
                f.write("=" * 50 + "\n")
                f.write(f"{'Date':<15} {'Leave Hours':<15}\n")
                f.write("-" * 50 + "\n")

                # Write each row from the treeview
                for item in self.results_tree.get_children():
                    values = self.results_tree.item(item)['values']
                    date_str = values[0]
                    hours_str = values[1]
                    f.write(f"{date_str:<15} {hours_str:<15}\n")

                f.write("=" * 50 + "\n")

            messagebox.showinfo("Export Successful", f"Results successfully exported to:\n{filename}")

        except Exception as e:
            messagebox.showerror("Export Error", f"Error writing file:\n{e}")

    def exit_application(self):
        """Exit the application."""
        self.root.quit()


def main():
    root = tk.Tk()
    app = LeaveCalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
