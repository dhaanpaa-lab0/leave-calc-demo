from datetime import timedelta, datetime

def cobol_hours_to_timedelta(value: str) -> timedelta:
    """
    Convert COBOL-style HH.MM into a Python timedelta.
    The portion after the dot is *minutes*, not decimals.
    """
    # Always treat input as a string to avoid float rounding issues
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


# -----------------------------------------
# Interactive usage
# -----------------------------------------

def main():
    print("Leave Hours Accumulation Calculator")
    print("=" * 50)
    print()

    # Get starting hours
    while True:
        starting_input = input("Enter starting hours (HH.MM): ").strip()
        if not starting_input:
            print("Starting hours cannot be empty. Please try again.")
            continue
        try:
            starting_hours = cobol_hours_to_timedelta(starting_input)
            print(f"Starting hours: {timedelta_to_cobol_hhmm(starting_hours)}\n")
            break
        except (ValueError, Exception) as e:
            print(f"Error: {e}. Please try again.\n")

    # Get as-of date
    while True:
        date_input = input("Enter as-of date (MM/DD/YY): ").strip()
        if not date_input:
            print("Date cannot be empty. Please try again.")
            continue
        try:
            as_of_date = datetime.strptime(date_input, "%m/%d/%y")
            print(f"As-of date: {as_of_date.strftime('%m/%d/%Y')}\n")
            break
        except ValueError as e:
            print(f"Error: Invalid date format. Please use MM/DD/YY.\n")

    # Get leave hours per pay period
    while True:
        accum_input = input("Enter leave hours per pay period (HH.MM): ").strip()
        if not accum_input:
            print("Leave hours cannot be empty. Please try again.")
            continue
        try:
            hours_per_period = cobol_hours_to_timedelta(accum_input)
            print(f"Hours per pay period: {timedelta_to_cobol_hhmm(hours_per_period)}\n")
            break
        except (ValueError, Exception) as e:
            print(f"Error: {e}. Please try again.\n")

    # Get number of pay periods
    while True:
        periods_input = input("Enter number of pay periods to calculate: ").strip()
        if not periods_input:
            print("Number of pay periods cannot be empty. Please try again.")
            continue
        try:
            num_periods = int(periods_input)
            if num_periods < 1:
                print("Number of pay periods must be at least 1. Please try again.\n")
                continue
            print(f"Number of pay periods: {num_periods}\n")
            break
        except ValueError:
            print("Error: Please enter a valid number.\n")

    # Calculate and display results
    print("\n" + "=" * 50)
    print("LEAVE HOURS PROJECTION")
    print("=" * 50)
    print(f"{'Date':<15} {'Leave Hours':<15}")
    print("-" * 50)

    # Store results for export
    results = []

    # Starting point
    current_date = as_of_date
    current_hours = starting_hours
    date_str = current_date.strftime('%m/%d/%Y')
    hours_str = timedelta_to_cobol_hhmm(current_hours)
    print(f"{date_str:<15} {hours_str:<15}")
    results.append((date_str, hours_str))

    # Calculate for each pay period (every 2 weeks = 14 days)
    for period in range(1, num_periods + 1):
        current_date = current_date + timedelta(days=14)
        current_hours = current_hours + hours_per_period
        date_str = current_date.strftime('%m/%d/%Y')
        hours_str = timedelta_to_cobol_hhmm(current_hours)
        print(f"{date_str:<15} {hours_str:<15}")
        results.append((date_str, hours_str))

    print("=" * 50)

    # Offer to export results
    print()
    export_choice = input("Would you like to export these results to a text file? (y/n): ").strip().lower()
    if export_choice in ('y', 'yes'):
        while True:
            filename = input("Enter filename (e.g., leave_projection.txt): ").strip()
            if not filename:
                print("Filename cannot be empty. Please try again.")
                continue

            try:
                with open(filename, 'w') as f:
                    f.write("LEAVE HOURS PROJECTION\n")
                    f.write("=" * 50 + "\n")
                    f.write(f"{'Date':<15} {'Leave Hours':<15}\n")
                    f.write("-" * 50 + "\n")
                    for date_str, hours_str in results:
                        f.write(f"{date_str:<15} {hours_str:<15}\n")
                    f.write("=" * 50 + "\n")
                print(f"Results successfully exported to {filename}")
                break
            except Exception as e:
                print(f"Error writing file: {e}")
                retry = input("Try again with a different filename? (y/n): ").strip().lower()
                if retry not in ('y', 'yes'):
                    break


if __name__ == "__main__":
    main()

