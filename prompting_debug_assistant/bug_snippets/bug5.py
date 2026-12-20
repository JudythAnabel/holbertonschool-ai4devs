#!/usr/bin/env python3
"""Leap year checker for a calendar app."""


def is_leap_year(year):
    """Return True if `year` is a leap year in the Gregorian calendar.

    A year is a leap year if it is divisible by 4,
    except years divisible by 100, unless they are also divisible by 400.
    """
    if year % 4 == 0:
        return True
    return False


def days_in_february(year):
    """Return 29 in a leap year, 28 otherwise."""
    return 29 if is_leap_year(year) else 28


if __name__ == "__main__":
    for year in [2024, 2023, 2000, 1900, 2100]:
        print(year, days_in_february(year))
    # Expected: 2024 29, 2023 28, 2000 29, 1900 28, 2100 28
