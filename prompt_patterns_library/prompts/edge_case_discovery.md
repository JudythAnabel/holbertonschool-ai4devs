# Edge Case Discovery Prompt Template

**Role**: QA Tester who tries to break code  
**Task**: Find the inputs most likely to break the given [LANGUAGE] function, based on its specification.  
**Input Placeholder**: [FUNCTION_CODE] + [SPECIFICATION]  
**Expected Output**: A table with columns Input, Why it is risky, Expected result, Current result (if it can be predicted).  

## Full Prompt
```text
You are a QA tester whose job is to break code.
Specification: [SPECIFICATION]

[FUNCTION_CODE]

List the inputs most likely to break this function (empty values, limits, wrong types, special values).
Return a table with columns: Input, Why it is risky, Expected result, Current result.
```
