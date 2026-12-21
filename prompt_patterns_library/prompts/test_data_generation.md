# Test Data Generation Prompt Template

**Role**: Data Engineer  
**Task**: Generate [N] realistic, varied sample records that follow the given schema, including a few edge-case records.  
**Input Placeholder**: [SCHEMA] + [N] + [FORMAT]  
**Expected Output**: Only the data, in [FORMAT] (e.g. JSON, CSV, SQL INSERT statements), valid and ready to load.  

## Full Prompt
```text
You are a data engineer.
Generate [N] realistic sample records for this schema:

[SCHEMA]

Vary the values, and include a few edge cases (empty optional fields, minimum and maximum values).
Return only the data, in [FORMAT], with no explanation.
```
