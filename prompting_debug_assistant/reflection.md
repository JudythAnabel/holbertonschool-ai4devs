# Reflection on AI-Assisted Debugging

## Introduction
For this project I wrote six buggy snippets in Python, JavaScript and C, each with a different kind of bug: an off-by-one loop, a data type mix-up, a runtime exception, a syntax error, a logic error and a misuse of `sizeof`. I gave each one to an AI assistant with the same prompt, plus the expected output and any error message or stack trace. Then I tested every fix it suggested, including the alternatives, before saving the corrected files.

## AI Strengths
The AI was fastest when the bug produced a clear signal. The missing semicolon in `bug4.c` and the `sizeof` bug in `bug6.c` were solved immediately, because the compiler message or warning pointed straight at the problem. It also explained root causes well, not just fixes. For `bug2.js` it said that "`split(',')` returns an array of strings", and for `bug3.py` it noticed that the crash happened in `average` but the missing check belonged in `report`. That difference between where an error appears and where the fix goes is something I would not always have seen on my own. It also added useful warnings I did not ask for, like floating-point problems when adding prices.

## AI Weaknesses
The hardest bugs were the ones with no error at all. The leap year function in `bug5.py` returned wrong answers silently, and the AI could only find the problem because my prompt included the expected output for 1900 and 2100. With a vague prompt like "this doesn't work", it would have had nothing to compare against. Some alternative fixes were also wrong. `parseInt()` for the cart total gave 34 instead of 35 because it drops decimals, and a `#define NUM_SCORES 5` fix for `bug6.c` worked for one array but read past the end of a smaller one. Both looked reasonable in the explanation and only failed when I ran them.

## Human Role
My role was to define what "correct" means and to verify it. I wrote the intended behavior for each bug, chose which fix to keep when several worked, and added test cases for edge cases, such as a window as long as the list, an empty classroom, and comparing my leap year function with `calendar.isleap` for 3000 years. The AI does not know the requirements unless I state them, and it cannot be trusted to have run its own suggestions. My trust level ended up high for its diagnoses, but only medium for its fixes until they passed my tests.

## Conclusion
Overall, the AI made debugging faster, especially for explaining why something failed. The quality of its answers depended directly on the quality of my prompt: code, error message, expected output and actual output. In real-world debugging I would use AI as a fast second pair of eyes, never as the final judge: every fix still has to be run, tested on edge cases, and understood well enough to explain in my own words.
