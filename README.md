# Leave Hours Accumulation Calculator

A Python-based calculator that projects leave hours balances over multiple pay periods using COBOL-style time formatting.

## Overview

This tool helps calculate and visualize how leave hours accumulate over time based on a starting balance, accrual rate per pay period, and bi-weekly pay period schedule.

**Two versions available:**
- **Command-line interface** (`calc_date.py`) - Interactive text-based prompts
- **Graphical user interface** (`calc_date_gui.py`) - TKinter-based GUI with form inputs and table display

## Requirements

- Python >= 3.12

## Installation

This project uses `uv` for dependency management. To set up:

```bash
uv sync
```

Alternatively, since there are no external dependencies, you can run the script directly with Python 3.12+.

## Usage

### Command-Line Version

Run the interactive command-line calculator:

```bash
python calc_date.py
```

The program will prompt you for:

1. **Starting hours** - Your current leave balance in HH.MM format
2. **As-of date** - The reference date for the starting balance (MM/DD/YY)
3. **Leave hours per pay period** - How many hours you accrue each pay period (HH.MM)
4. **Number of pay periods** - How many future pay periods to project

### Example Session

```
Leave Hours Accumulation Calculator
==================================================

Enter starting hours (HH.MM): 40.30
Starting hours: 40.30

Enter as-of date (MM/DD/YY): 01/15/25
As-of date: 01/15/2025

Enter leave hours per pay period (HH.MM): 8.00
Hours per pay period: 8.00

Enter number of pay periods to calculate: 6
Number of pay periods: 6

==================================================
LEAVE HOURS PROJECTION
==================================================
Date            Leave Hours
--------------------------------------------------
01/15/2025      40.30
01/29/2025      48.30
02/12/2025      56.30
02/26/2025      64.30
03/12/2025      72.30
03/26/2025      80.30
04/09/2025      88.30
==================================================

Would you like to export these results to a text file? (y/n): y
Enter filename (e.g., leave_projection.txt): my_leave_hours.txt
Results successfully exported to my_leave_hours.txt
```

### GUI Version

Run the graphical user interface:

```bash
python calc_date_gui.py
```

The GUI provides:
- Form-based input fields for all parameters
- **Calculate** button to generate projections
- **Clear** button to reset the form
- **Export** button to save results to a text file (with file save dialog)
- **Exit** button to close the application
- Results displayed in a scrollable table
- Input validation with error dialogs
- Starting balance row highlighted in light blue

**Input fields:**
1. **Starting Hours (HH.MM)** - Your current leave balance
2. **As-of Date (MM/DD/YY)** - The reference date for the starting balance
3. **Hours per Pay Period (HH.MM)** - How many hours you accrue each pay period
4. **Number of Pay Periods** - How many future pay periods to project

The results appear in a table showing the date and projected leave hours for each pay period, starting with your initial balance and advancing through each 14-day period.

## COBOL Time Format

This calculator uses a COBOL-style time format where:

- Format: `HH.MM`
- `HH` = hours
- `MM` = **minutes** (NOT decimal hours)

**Examples:**
- `8.00` = 8 hours and 0 minutes
- `8.30` = 8 hours and 30 minutes
- `5.45` = 5 hours and 45 minutes

**Important:** `5.30` means 5 hours and 30 minutes, NOT 5.3 hours (which would be 5 hours and 18 minutes).

## Pay Period Calculation

The calculator uses a bi-weekly pay period schedule:
- Each pay period is 14 days (2 weeks)
- Projections advance by 14-day intervals from the as-of date

## Project Structure

### calc_date.py (Command-Line Version)
- Interactive command-line calculator
- `cobol_hours_to_timedelta()` - Converts COBOL HH.MM format to Python timedelta
- `timedelta_to_cobol_hhmm()` - Converts timedelta back to COBOL HH.MM format
- `main()` - Interactive CLI interface with input validation and text-based output

### calc_date_gui.py (GUI Version)
- TKinter-based graphical user interface
- `cobol_hours_to_timedelta()` - Same COBOL format conversion function
- `timedelta_to_cobol_hhmm()` - Same timedelta-to-COBOL conversion function
- `LeaveCalculatorGUI` class - Main GUI application
  - `create_widgets()` - Builds the form interface with input fields and results table
  - `validate_inputs()` - Validates all user inputs and displays error messages
  - `calculate()` - Performs projection calculations and updates the results table
  - `clear_form()` - Resets all inputs and clears results
  - `export_results()` - Exports results to a text file using file save dialog
  - `exit_application()` - Closes the application
