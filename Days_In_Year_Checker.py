def is_year_leap(year):
    if not isinstance(year, int) or year < 1:
        return None

    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


def days_in_month(year, month):
    if not isinstance(year, int) or year < 1:
        return None
    if not isinstance(month, int) or month < 1 or month > 12:
        return None

    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2 and is_year_leap(year):
        return 29
    return days[month - 1]


def day_of_year(year, month, day):
    if not isinstance(year, int) or year < 1:
        return None
    if not isinstance(month, int) or month < 1 or month > 12:
        return None
    if not isinstance(day, int):
        return None

    month_days = days_in_month(year, month)
    if month_days is None or day < 1 or day > month_days:
        return None

    total_days = 0
    for m in range(1, month):
        total_days += days_in_month(year, m)
    return total_days + day


def run_tests():
    test_cases = [
        # Valid standard-year dates
        ((2001, 1, 1), 1),
        ((2001, 2, 28), 59),
        ((2001, 7, 3), 184),
        ((2001, 12, 31), 365),
        # Valid leap-year dates
        ((2000, 2, 29), 60),
        ((2000, 12, 31), 366),
        ((2024, 3, 1), 61),
        # Invalid month/day combinations
        ((2001, 2, 29), None),
        ((2023, 4, 31), None),
        ((2023, 6, 0), None),
        ((2023, 13, 10), None),
        ((2023, 0, 10), None),
        # Invalid types/values
        ((0, 1, 1), None),
        ((-10, 1, 1), None),
        ((2023, "2", 10), None),
        ((2023, 2, "10"), None),
    ]

    passed = 0
    for args, expected in test_cases:
        result = day_of_year(*args)
        if result == expected:
            passed += 1
        else:
            print(f"FAIL: day_of_year{args} -> {result}, expected {expected}")

    print(f"Passed {passed}/{len(test_cases)} tests")


if __name__ == "__main__":
    run_tests()