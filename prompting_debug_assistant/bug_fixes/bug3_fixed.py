#!/usr/bin/env python3
"""Report card: the average grade of every student (fixed)."""
import io
from contextlib import redirect_stdout


def average(grades):
    """Return the average of a list of grades."""
    return sum(grades) / len(grades)


def report(students):
    """Print each student's name and average, one per line."""
    for name, grades in students.items():
        if not grades:
            print("{}: no grades".format(name))
        else:
            print("{}: {:.1f}".format(name, average(grades)))


if __name__ == "__main__":
    classroom = {
        "Ana": [90, 85, 100],
        "Luis": [70, 80],
        "Marta": [],
        "Pedro": [88],
    }
    report(classroom)

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        report(classroom)
    assert buffer.getvalue() == ("Ana: 91.7\nLuis: 75.0\n"
                                 "Marta: no grades\nPedro: 88.0\n")

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        report({})
    assert buffer.getvalue() == ""
    print("All tests passed")
