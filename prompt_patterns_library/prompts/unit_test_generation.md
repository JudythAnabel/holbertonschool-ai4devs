# Unit Test Generation Prompt Template

**Role**: Test Engineer  
**Task**: Write unit tests with [FRAMEWORK] (e.g. unittest, pytest, Jest) for the given [LANGUAGE] function.  
**Input Placeholder**: [FUNCTION_CODE] + [FRAMEWORK]  
**Expected Output**: One runnable test file that covers normal cases, edge cases and error cases, with one short comment per test.  

## Full Prompt
```text
You are a test engineer.
Write unit tests with [FRAMEWORK] for this [LANGUAGE] function:

[FUNCTION_CODE]

Cover normal cases, edge cases (empty, zero, very large, wrong type) and error cases.
Return one runnable test file, with a short comment above each test saying what it checks.
```
