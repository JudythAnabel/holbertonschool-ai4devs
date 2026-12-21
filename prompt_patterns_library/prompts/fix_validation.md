# Fix Validation Prompt Template

**Role**: QA Engineer  
**Task**: Check whether the fixed [LANGUAGE] code really solves the described bug and does not break other cases.  
**Input Placeholder**: [ORIGINAL_CODE] + [FIXED_CODE] + [BUG_DESCRIPTION]  
**Expected Output**: A list of test cases (input, expected output) including edge cases, then a verdict: complete fix, partial fix or not fixed, with the reason.  

## Full Prompt
```text
You are a QA engineer.
Bug: [BUG_DESCRIPTION]

Original code:
[ORIGINAL_CODE]

Fixed code:
[FIXED_CODE]

List the test cases I should run (input and expected output), including edge cases.
Then give a verdict: "Complete fix", "Partial fix" or "Not fixed", and explain why.
```
