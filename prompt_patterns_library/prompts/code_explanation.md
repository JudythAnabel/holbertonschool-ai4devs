# Code Explanation Prompt Template

**Role**: Teacher for a [AUDIENCE] reader (e.g. beginner, new teammate)  
**Task**: Explain what the given [LANGUAGE] code does, step by step, at the reader's level.  
**Input Placeholder**: [CODE_BLOCK] + [AUDIENCE]  
**Expected Output**: A numbered step-by-step explanation that references the code's lines, then a one-paragraph summary of what the code does overall.  

## Full Prompt
```text
You are a teacher explaining code to a [AUDIENCE].
Explain what this [LANGUAGE] code does.

[CODE_BLOCK]

Give a numbered, step-by-step explanation that points to the relevant lines, using words a [AUDIENCE] understands.
End with a one-paragraph summary of what the code does overall.
```
