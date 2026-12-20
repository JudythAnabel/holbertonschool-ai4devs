# Bug Reports

## Bug Report – bug1.py
- **File**: `bug_snippets/bug1.py` → fixed in `bug_fixes/bug1_fixed.py`  
- **Summary**: Off-by-one error in the loop that builds a moving average: the last window is always missing.  
- **Root Cause**: A list of `n` values has `n - window + 1` windows, but the loop used `range(len(values) - window)`, one too few. With `window == len(values)` the range was empty.  
- **Resolution**: AI suggestion applied as-is: `range(len(values) - window + 1)`. Manual: tested an alternative (looping over end positions), which also worked, and added four test cases, including the edge cases `window == len(values)` and `window > len(values)`.  
- **Before / After**: `for start in range(len(values) - window):` → `for start in range(len(values) - window + 1):`  
- **Lesson Learned**: Count the iterations a loop needs before writing its bound, and always test the edge case where the size equals the length.

## Bug Report – bug2.js
- **File**: `bug_snippets/bug2.js` → fixed in `bug_fixes/bug2_fixed.js`  
- **Summary**: The cart total glued the prices together (`$019.995.0110`) instead of adding them (`$35`).  
- **Root Cause**: `split(',')` returns strings, and in JavaScript `number + string` concatenates instead of adding.  
- **Resolution**: AI suggestion: convert with `Number(price)`. Manual: tested the alternatives the AI listed; `parseFloat` and unary `+` also worked, but `parseInt` gave `34` because it drops decimals, so it was rejected.  
- **Before / After**: `total = total + price;` → `total = total + Number(price);`  
- **Lesson Learned**: Data from text (forms, CSV, URLs) is always a string; convert it on purpose, and test with decimals, not only whole numbers.

## Bug Report – bug3.py
- **File**: `bug_snippets/bug3.py` → fixed in `bug_fixes/bug3_fixed.py`  
- **Summary**: The report crashed with `ZeroDivisionError` on a student with no grades, so the rest of the class was never printed.  
- **Root Cause**: `average` divides by `len(grades)`, which is 0 for an empty list, and `report` never handled that case. The stack trace pointed at `average` (line 7), but the missing check belonged in `report`.  
- **Resolution**: AI suggestion: check `if not grades:` in `report` and print `no grades`. Manual: compared it with the two other AI options (`average` returning `None`, and `try`/`except ZeroDivisionError`), which gave the same output; kept the explicit check for clarity. The message text comes from the intended behavior.  
- **Before / After**: `print("{}: {:.1f}".format(name, average(grades)))` → `if not grades: print("{}: no grades".format(name))` / `else:` the original print.  
- **Lesson Learned**: The line in a stack trace is where the error appears, not always where the fix goes. Handle empty input before dividing.

## Bug Report – bug4.c
- **File**: `bug_snippets/bug4.c` → fixed in `bug_fixes/bug4_fixed.c`  
- **Summary**: The program did not compile.  
- **Root Cause**: Missing semicolon after `result = result * i` in the `for` loop. GCC reported it at the next token, `return`, one line below the real mistake.  
- **Resolution**: AI suggestion applied as-is: add the `;`. Verified with `gcc -Wall -Wextra -Werror` and checked the printed values 0! to 5!.  
- **Before / After**: `result = result * i` → `result = result * i;`  
- **Lesson Learned**: For a syntax error, look at the line the compiler names **and** the line just before it.

## Bug Report – bug5.py
- **File**: `bug_snippets/bug5.py` → fixed in `bug_fixes/bug5_fixed.py`  
- **Summary**: 1900 and 2100 were reported as leap years.  
- **Root Cause**: The function implemented only the "divisible by 4" part of the rule and skipped the exceptions for centuries, even though its own docstring describes them. No error was raised, so only testing specific years revealed the bug.  
- **Resolution**: AI suggestion: `year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)`. Manual: tested the AI's alternatives (`calendar.isleap` and nested `if`s) and added a check that the fix agrees with `calendar.isleap` for every year from 1 to 3000.  
- **Before / After**: `if year % 4 == 0: return True` → `return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)`  
- **Lesson Learned**: A logic bug gives no error message; test with the known special cases (1900, 2000, 2100) and compare with a trusted reference when one exists.

## Bug Report – bug6.c
- **File**: `bug_snippets/bug6.c` → fixed in `bug_fixes/bug6_fixed.c`  
- **Summary**: The average of `{10, 20, 30, 40, 50}` printed 15.0 instead of 30.0.  
- **Root Cause**: Inside a function, an array parameter is really a pointer, so `sizeof(scores) / sizeof(scores[0])` gave 8 / 4 = 2 on a 64-bit machine, and only two scores were averaged.  
- **Resolution**: AI suggestion: compute the count in `main` and pass it as a parameter, plus return `0.0` when the count is 0. Manual: tested the `#define NUM_SCORES 5` alternative and rejected it, because it read past the end of a 2-element array and printed 15.0 instead of 7.5.  
- **Before / After**: `double average(int scores[])` with `sizeof` inside → `double average(int scores[], int count)`, called as `average(scores, sizeof(scores) / sizeof(scores[0]))`  
- **Lesson Learned**: In C, pass an array's length along with the array, and treat compiler warnings as bugs: `gcc -Wall` had already flagged this one.
