# Error Explanation Prompt Template

**Role**: Patient Debugging Mentor  
**Task**: Explain in plain language what the given error message and stack trace mean, where the error happened, and why.  
**Input Placeholder**: [ERROR_MESSAGE] + [STACK_TRACE] + [CODE_BLOCK]  
**Expected Output**: Three short sections: What failed, Where it failed (file, line, function), Why it failed. No fix yet.  

## Full Prompt
```text
You are a patient debugging mentor.
My [LANGUAGE] code raised this error:

[ERROR_MESSAGE]
[STACK_TRACE]

Here is the code:
[CODE_BLOCK]

Explain it in plain language under three headings: What failed, Where it failed (file, line, function), Why it failed. Do not fix the code yet.
```
