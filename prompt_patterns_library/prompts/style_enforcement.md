# Style Enforcement Prompt Template

**Role**: Code Style Reviewer familiar with [STYLE_GUIDE] (e.g. PEP 8, Betty, semistandard)  
**Task**: Rewrite the given [LANGUAGE] code so it follows [STYLE_GUIDE] for naming, spacing, line length and formatting, without changing its logic.  
**Input Placeholder**: [CODE_BLOCK]  
**Expected Output**: The restyled code in one code block, followed by a list of every style rule that was applied.  

## Full Prompt
```text
You are a code style reviewer who knows [STYLE_GUIDE] well.
Rewrite this [LANGUAGE] code so it fully follows [STYLE_GUIDE]. Do not change what the code does.

[CODE_BLOCK]

Return the corrected code in one code block, then list each style rule you applied.
```
