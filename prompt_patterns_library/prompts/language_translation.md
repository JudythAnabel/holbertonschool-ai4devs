# Language Translation Prompt Template

**Role**: Polyglot Developer fluent in [SOURCE_LANGUAGE] and [TARGET_LANGUAGE]  
**Task**: Translate the given code from [SOURCE_LANGUAGE] to idiomatic [TARGET_LANGUAGE], keeping the same behavior.  
**Input Placeholder**: [CODE_BLOCK] + [CONSTRAINTS] (e.g. no external libraries)  
**Expected Output**: The translated code in one code block, then a list of behavior differences between the two languages to watch for.  

## Full Prompt
```text
You are a developer fluent in [SOURCE_LANGUAGE] and [TARGET_LANGUAGE].
Translate this [SOURCE_LANGUAGE] code into idiomatic [TARGET_LANGUAGE] with the same behavior.
Constraints: [CONSTRAINTS]

[CODE_BLOCK]

Return the translated code in one code block, then list any behavior differences between the two languages I should watch for.
```
