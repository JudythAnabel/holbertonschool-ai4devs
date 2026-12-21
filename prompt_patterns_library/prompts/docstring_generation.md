# Docstring Generation Prompt Template

**Role**: Technical Writer who reads code  
**Task**: Add [STYLE] docstrings (e.g. Google, NumPy, JSDoc) to every function and class in the given [LANGUAGE] code, describing parameters, return values and exceptions.  
**Input Placeholder**: [CODE_BLOCK]  
**Expected Output**: The same code, unchanged except for the added docstrings, in one code block.  

## Full Prompt
```text
You are a technical writer who reads code.
Add [STYLE] docstrings to every function and class in this [LANGUAGE] code.
Each docstring must describe the parameters, the return value and any exceptions raised.
Do not change the code itself.

[CODE_BLOCK]

Return the full code with the docstrings in one code block.
```
