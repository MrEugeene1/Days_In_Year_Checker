# Day of Year Checker (Python)

## Project Summary
This project implements and tests a function that receives three arguments:

1. `year`
2. `month`
3. `day`

The function returns the corresponding day number in the year (from 1 to 365/366), or `None` when any argument is invalid.

The solution reuses previously implemented helper functions:

- `is_year_leap(year)`
- `days_in_month(year, month)`

## Functional Requirements
The `day_of_year(year, month, day)` function must:

- Return a valid day-of-year integer for valid input dates.
- Return `None` for invalid inputs (invalid year, month, day, or argument type).
- Correctly support leap years.

## Validation Rules
The implementation applies these checks:

- `year` must be a positive integer.
- `month` must be an integer between 1 and 12.
- `day` must be an integer and valid for the given month/year.

## Leap Year Logic
A year is leap if:

- It is divisible by 400, or
- It is divisible by 4 and not divisible by 100.

Otherwise, it is not a leap year.

## Included Tests
The script contains a built-in test runner with coverage for:

- Standard-year dates (start, middle, end of year)
- Leap-year dates (including February 29)
- Invalid date combinations
- Invalid month/day ranges
- Invalid argument types and invalid year values

When executed, the script prints a test summary in this format:

`Passed X/Y tests`

## How to Run
From the project folder:

```bash
python Days_In_Year_Checker.py
```

## File Structure
- `Days_In_Year_Checker.py` - function implementations and test suite
- `README.md` - project documentation

## Example Behavior
- `day_of_year(2000, 12, 31)` returns `366`
- `day_of_year(2001, 12, 31)` returns `365`
- `day_of_year(2001, 2, 29)` returns `None`

## Notes
The implementation is intentionally straightforward and educational, designed to emphasize correctness, input validation, and reuse of helper functions.


