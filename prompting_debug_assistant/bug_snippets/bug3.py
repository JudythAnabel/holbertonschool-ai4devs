#!/usr/bin/env python3
"""Report card: the average grade of every student."""


def average(grades):
    """Return the average of a list of grades."""
    return sum(grades) / len(grades)


def report(students):
    """Print each student's name and average, one per line."""
    for name, grades in students.items():
        print("{}: {:.1f}".format(name, average(grades)))


if __name__ == "__main__":
    classroom = {
        "Ana": [90, 85, 100],
        "Luis": [70, 80],
        "Marta": [],
        "Pedro": [88],
    }
    report(classroom)
    # Expected: every student printed; a student with no grades
    # should show "Marta: no grades" instead of an average.
