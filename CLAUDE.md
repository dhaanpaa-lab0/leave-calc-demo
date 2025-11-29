# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python-based leave hours accumulation calculator that projects leave balances over multiple pay periods. The application uses a COBOL-style time format (HH.MM where the portion after the decimal is minutes, not decimal hours).

## Key Commands

**Run the application:**
```bash
python calc_date.py
```

**Python version:**
Requires Python >= 3.12 (see pyproject.toml)

## Architecture

**Single-file application:** All logic is in `calc_date.py`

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

**Interactive Flow:**
The `main()` function prompts for:
1. Starting leave hours (HH.MM)
2. As-of date (MM/DD/YY)
3. Leave hours accrued per pay period (HH.MM)
4. Number of pay periods to project

Then displays a table showing projected leave hours at each future pay period date.
