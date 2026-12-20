# Bug Descriptions

## Bug 1 – bug1.py
**Intended Behavior**: Return a list with the average of every group of `window` consecutive values (a moving average).  
**Issue Type**: Off-by-one error.  
**Notes**: The last window is always missing: `moving_average([20, 22, 24, 26, 28], 2)` returns 3 averages instead of 4, and when `window == len(values)` it returns an empty list instead of `[24.0]`.

## Bug 2 – bug2.js
**Intended Behavior**: Add up the prices in a comma-separated string and print the cart total, e.g. `'19.99,5.01,10'` gives `Total: $35`.  
**Issue Type**: Misuse of data types.  
**Notes**: The output is `Total: $019.995.0110` instead of `Total: $35`, and `'3,4'` gives `Total: $034` instead of `Total: $7`.

## Bug 3 – bug3.py
**Intended Behavior**: Print every student's average grade with one decimal; a student with no grades should show `no grades`.  
**Issue Type**: Runtime exception.  
**Notes**: The program prints Ana and Luis, then crashes with `ZeroDivisionError: division by zero` when it reaches Marta, whose grade list is empty, so Pedro is never printed.

## Bug 4 – bug4.c
**Intended Behavior**: Compute n! with a loop and print 0! to 5! (1, 1, 2, 6, 24, 120).  
**Issue Type**: Syntax error.  
**Notes**: The file does not compile: `gcc` stops with `error: expected ';' before 'return'` in `factorial`.

## Bug 5 – bug5.py
**Intended Behavior**: Return `True` for leap years: divisible by 4, except years divisible by 100 unless they are also divisible by 400.  
**Issue Type**: Logic error.  
**Notes**: 2024, 2023 and 2000 are correct, but 1900 and 2100 are reported as leap years (February with 29 days) when they are not.

## Bug 6 – bug6.c
**Intended Behavior**: Return the average of all the scores in the array; `{10, 20, 30, 40, 50}` should print `Average: 30.0`.  
**Issue Type**: Misuse of data types (`sizeof` on an array passed to a function).  
**Notes**: The program prints `Average: 15.0` on a 64-bit machine: only part of the array is counted. `gcc -Wall` warns about `sizeof` on an array function parameter.
