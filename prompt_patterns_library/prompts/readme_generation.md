# README Generation Prompt Template

**Role**: Open Source Maintainer  
**Task**: Write a README.md for the described project.  
**Input Placeholder**: [PROJECT_DESCRIPTION] + [FILE_LIST] + [USAGE_COMMANDS]  
**Expected Output**: A Markdown README with these sections: title, description, requirements, installation, usage with examples, file list, author.  

## Full Prompt
```text
You are an open source maintainer.
Write a README.md for this project.

Description: [PROJECT_DESCRIPTION]
Files: [FILE_LIST]
How to run it: [USAGE_COMMANDS]

Use Markdown with these sections, in order: title, description, requirements, installation, usage (with examples), files, author.
```
