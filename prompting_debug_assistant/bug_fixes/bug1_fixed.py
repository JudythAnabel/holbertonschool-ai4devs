#!/usr/bin/env python3
"""Moving average of a list of numbers (fixed)."""


def moving_average(values, window):
    """Return the average of every group of `window` consecutive values."""
    averages = []
    for start in range(len(values) - window + 1):
        group = values[start:start + window]
        averages.append(sum(group) / window)
    return averages


if __name__ == "__main__":
    temperatures = [20, 22, 24, 26, 28]
    print(moving_average(temperatures, 2))
    print(moving_average(temperatures, 5))
    print(moving_average(temperatures, 1))
    print(moving_average(temperatures, 6))

    assert moving_average(temperatures, 2) == [21.0, 23.0, 25.0, 27.0]
    assert moving_average(temperatures, 5) == [24.0]
    assert moving_average(temperatures, 1) == [20.0, 22.0, 24.0, 26.0, 28.0]
    assert moving_average(temperatures, 6) == []
    print("All tests passed")
