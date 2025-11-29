# Leave Hours Accumulation Calculator

A Python-based calculator that projects leave hours balances over multiple pay periods using COBOL-style time formatting.

## Overview

This tool helps calculate and visualize how leave hours accumulate over time based on a starting balance, accrual rate per pay period, and bi-weekly pay period schedule.

## Requirements

- Python >= 3.12

## Installation

This project uses `uv` for dependency management. To set up:

```bash
uv sync
```

Alternatively, since there are no external dependencies, you can run the script directly with Python 3.12+.

## Usage

Run the interactive calculator:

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
```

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

- `calc_date.py` - Main application with interactive calculator
  - `cobol_hours_to_timedelta()` - Converts COBOL HH.MM format to Python timedelta
  - `timedelta_to_cobol_hhmm()` - Converts timedelta back to COBOL HH.MM format
  - `main()` - Interactive CLI interface
