# Root Cause Analysis Prompt Template

**Role**: Senior Debugger  
**Task**: Find why the given [LANGUAGE] code produces a wrong result without raising an error, by comparing the expected and actual output.  
**Input Placeholder**: [CODE_BLOCK] + [INPUT] + [EXPECTED_OUTPUT] + [ACTUAL_OUTPUT]  
**Expected Output**: Up to 3 ranked hypotheses, the confirmed root cause with the line involved, and the smallest fix as a code block.  

## Full Prompt
```text
You are a senior debugger.
This [LANGUAGE] code gives a wrong result but no error.

[CODE_BLOCK]

Input: [INPUT]
Expected output: [EXPECTED_OUTPUT]
Actual output: [ACTUAL_OUTPUT]

List up to 3 possible causes ranked by likelihood, then name the root cause and the line involved, then give the smallest fix as a code block.
```
