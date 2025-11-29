# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python-based leave hours accumulation calculator that projects leave balances over multiple pay periods. The application uses a COBOL-style time format (HH.MM where the portion after the decimal is minutes, not decimal hours).

**Two versions available:**
- `calc_date.py` - Command-line interactive version
- `calc_date_gui.py` - TKinter GUI version

## Key Commands

**Run the command-line version:**
```bash
python calc_date.py
```

**Run the GUI version:**
```bash
python calc_date_gui.py
```

**Python version:**
Requires Python >= 3.12 (see pyproject.toml)

## Architecture

**Two single-file implementations:**
- `calc_date.py` - Command-line version with interactive prompts
- `calc_date_gui.py` - TKinter GUI version with form inputs and table display

Both versions share the same core logic and COBOL time format conversion functions.

**COBOL Time Format Convention:**
- Input/output uses `HH.MM` format where `.MM` represents **minutes** (not decimal hours)
- Example: `5.32` means 5 hours and 32 minutes, NOT 5.32 hours
- Core conversion functions:
  - `cobol_hours_to_timedelta(value: str) -> timedelta` - Parses COBOL format to Python timedelta
  - `timedelta_to_cobol_hhmm(td: timedelta) -> str` - Converts timedelta back to COBOL format
- Always validates that minutes are in the range [0, 60)

**Calculation Logic:**
- Pay periods are hardcoded to 14-day intervals (bi-weekly)
- Starting from an as-of date, projects leave accumulation forward by adding hours per pay period
- All date calculations use Python's `datetime` and `timedelta` objects

**Interactive Flow (Command-line version):**
The `main()` function in `calc_date.py` prompts for:
1. Starting leave hours (HH.MM)
2. As-of date (MM/DD/YY)
3. Leave hours accrued per pay period (HH.MM)
4. Number of pay periods to project

Then displays a table showing projected leave hours at each future pay period date.

After displaying results, offers to export the table to a text file with user-specified filename.

**GUI Features (TKinter version):**
The `calc_date_gui.py` provides:
- Form-based input with labeled fields for all parameters
- Calculate, Clear, Export, and Exit buttons
- Input validation with error messages displayed in dialog boxes
- Results displayed in a scrollable table (Treeview widget)
- Starting balance row highlighted in light blue
- Export functionality with file save dialog for exporting results to text file
- Resizable window with responsive layout
