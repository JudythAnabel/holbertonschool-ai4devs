# Fix Validation

Each fixed file runs its own tests when executed: `assert` statements in Python, the `assert` module in JavaScript, and printed results checked against the expected values in C. The Python and JavaScript files print `All tests passed` at the end.

## Bug 1 – bug1_fixed.py
- **Input**: [20, 22, 24, 26, 28], window=2  
- **Expected Output**: [21.0, 23.0, 25.0, 27.0]  
- **Actual Output**: [21.0, 23.0, 25.0, 27.0] ✅
- **Input**: [20, 22, 24, 26, 28], window=5 (window equals the list length)  
- **Expected Output**: [24.0]  
- **Actual Output**: [24.0] ✅
- **Input**: [20, 22, 24, 26, 28], window=1  
- **Expected Output**: [20.0, 22.0, 24.0, 26.0, 28.0]  
- **Actual Output**: [20.0, 22.0, 24.0, 26.0, 28.0] ✅
- **Input**: [20, 22, 24, 26, 28], window=6 (window bigger than the list)  
- **Expected Output**: []  
- **Actual Output**: [] ✅
- **Manual tweaks**: None. The AI fix was applied as suggested; the four test cases were added.

## Bug 2 – bug2_fixed.js
- **Input**: '19.99,5.01,10'  
- **Expected Output**: Total: $35  
- **Actual Output**: Total: $35 ✅
- **Input**: '3,4'  
- **Expected Output**: Total: $7  
- **Actual Output**: Total: $7 ✅
- **Input**: '0.5,0.25'  
- **Expected Output**: Total: $0.75  
- **Actual Output**: Total: $0.75 ✅
- **Manual tweaks**: Chose `Number()` after testing the alternatives; `parseInt()` was rejected because it returned 34 instead of 35.

## Bug 3 – bug3_fixed.py
- **Input**: {"Ana": [90, 85, 100], "Luis": [70, 80], "Marta": [], "Pedro": [88]}  
- **Expected Output**: Ana: 91.7 / Luis: 75.0 / Marta: no grades / Pedro: 88.0  
- **Actual Output**: Ana: 91.7 / Luis: 75.0 / Marta: no grades / Pedro: 88.0 ✅
- **Input**: {} (no students)  
- **Expected Output**: nothing printed, no error  
- **Actual Output**: nothing printed, no error ✅
- **Manual tweaks**: The exact message `no grades` comes from the intended behavior in `bug_descriptions.md`. The output was captured with `redirect_stdout` to compare it in an `assert`.

## Bug 4 – bug4_fixed.c
- **Input**: `gcc -Wall -Wextra -Werror bug4_fixed.c`  
- **Expected Output**: compiles with no errors or warnings  
- **Actual Output**: compiles with no errors or warnings ✅
- **Input**: n = 0 to 5  
- **Expected Output**: 0! = 1, 1! = 1, 2! = 2, 3! = 6, 4! = 24, 5! = 120  
- **Actual Output**: 0! = 1, 1! = 1, 2! = 2, 3! = 6, 4! = 24, 5! = 120 ✅
- **Manual tweaks**: None.

## Bug 5 – bug5_fixed.py
- **Input**: 2024, 2023, 2000, 1900, 2100, 2400  
- **Expected Output**: 29, 28, 29, 28, 28, 29  
- **Actual Output**: 29, 28, 29, 28, 28, 29 ✅
- **Input**: every year from 1 to 3000, compared with `calendar.isleap()`  
- **Expected Output**: identical results for all 3000 years  
- **Actual Output**: identical results for all 3000 years ✅
- **Manual tweaks**: Added the comparison with the standard library's `calendar.isleap()` as an extra check.

## Bug 6 – bug6_fixed.c
- **Input**: {10, 20, 30, 40, 50}, count from `sizeof(scores) / sizeof(scores[0])` in `main`  
- **Expected Output**: Average: 30.0  
- **Actual Output**: Average: 30.0 ✅
- **Input**: {7, 8}, count 2  
- **Expected Output**: Average: 7.5  
- **Actual Output**: Average: 7.5 ✅
- **Input**: count 0  
- **Expected Output**: Average: 0.0 (no division by zero)  
- **Actual Output**: Average: 0.0 ✅
- **Input**: `gcc -Wall -Wextra -Werror bug6_fixed.c`  
- **Expected Output**: no warnings (the original `sizeof` warning is gone)  
- **Actual Output**: no warnings ✅
- **Manual tweaks**: Rejected the `#define NUM_SCORES 5` alternative after it printed 15.0 instead of 7.5 for a 2-element array.
