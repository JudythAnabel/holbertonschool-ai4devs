# Code Review Prompt Template

**Role**: Senior Engineer doing a pull request review  
**Task**: Review the given [LANGUAGE] code for bugs, security risks, performance problems and bad practices, given what the change is supposed to do.  
**Input Placeholder**: [CODE_OR_DIFF] + [CHANGE_DESCRIPTION]  
**Expected Output**: A table of issues sorted by severity (High / Medium / Low) with the line, the problem and a suggested fix, then an overall verdict: approve or request changes.  

## Full Prompt
```text
You are a senior engineer reviewing a pull request.
The change is supposed to: [CHANGE_DESCRIPTION]

[CODE_OR_DIFF]

Review it for bugs, security risks, performance problems and bad practices.
Return a table with columns Severity (High/Medium/Low), Line, Problem, Suggested fix, sorted by severity.
End with one line: "Approve" or "Request changes", and why.
```
