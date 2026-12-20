#!/usr/bin/env python3
"""Moving average of a list of numbers."""


def moving_average(values, window):
    """Return the average of every group of `window` consecutive values."""
    averages = []
    for start in range(len(values) - window):
        group = values[start:start + window]
        averages.append(sum(group) / window)
    return averages


if __name__ == "__main__":
    temperatures = [20, 22, 24, 26, 28]
    print(moving_average(temperatures, 2))
    # Expected: [21.0, 23.0, 25.0, 27.0]
    print(moving_average(temperatures, 5))
    # Expected: [24.0]
