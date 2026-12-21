# Prompt Use Cases

## Code Quality
- **Refactoring**
  - **Goal**: Improve readability and performance  
  - **Input**: Source function in [LANGUAGE]  
  - **Output**: Optimized code + explanation of each change  

- **Style Enforcement**
  - **Goal**: Enforce consistent naming and formatting following [STYLE_GUIDE] (e.g. PEP 8, Betty, semistandard)  
  - **Input**: Code block  
  - **Output**: Rewritten code with consistent style + list of the changes made  

- **Code Review**
  - **Goal**: Catch bugs, security risks and bad practices before merging  
  - **Input**: File or diff in [LANGUAGE] + short description of what the change should do  
  - **Output**: Prioritized list of issues (severity, line, suggested fix)  

## Debugging
- **Error Explanation**
  - **Goal**: Understand what an error message or stack trace means  
  - **Input**: Error message + full stack trace + the code that raised it  
  - **Output**: Plain-language explanation of what failed, where, and why  

- **Root Cause Analysis**
  - **Goal**: Find why code gives a wrong result without raising an error  
  - **Input**: Code + [INPUT] + [EXPECTED_OUTPUT] + [ACTUAL_OUTPUT]  
  - **Output**: Ranked hypotheses, the root cause, and the smallest fix  

- **Fix Validation**
  - **Goal**: Check that a proposed fix works and does not break other cases  
  - **Input**: Original code + fixed code + bug description  
  - **Output**: Edge cases to test + verdict on whether the fix is complete  

## Documentation
- **Docstring Generation**
  - **Goal**: Document functions and classes consistently  
  - **Input**: Function or class in [LANGUAGE] + docstring style [STYLE] (e.g. Google, NumPy, JSDoc)  
  - **Output**: Same code with docstrings for parameters, return values and exceptions  

- **README Generation**
  - **Goal**: Create a clear README for a project  
  - **Input**: Project description + file list + usage commands  
  - **Output**: README.md with description, installation, usage, examples and author  

- **Code Explanation**
  - **Goal**: Explain unfamiliar code to a [AUDIENCE] reader (e.g. beginner, new teammate)  
  - **Input**: Code block + the reader's level  
  - **Output**: Step-by-step explanation + one-paragraph summary  

## Testing
- **Unit Test Generation**
  - **Goal**: Create unit tests for a function  
  - **Input**: Function in [LANGUAGE] + test framework [FRAMEWORK] (e.g. unittest, pytest, Jest)  
  - **Output**: Test file covering normal, edge and error cases  

- **Edge Case Discovery**
  - **Goal**: Find inputs most likely to break the code  
  - **Input**: Function + its specification  
  - **Output**: List of edge cases with the expected result for each  

- **Test Data Generation**
  - **Goal**: Produce realistic sample data for tests  
  - **Input**: Data schema or model + number of records [N]  
  - **Output**: Data in [FORMAT] (e.g. JSON, CSV, SQL INSERT statements)  

## Code Translation and Design
- **Language Translation**
  - **Goal**: Port code from [SOURCE_LANGUAGE] to [TARGET_LANGUAGE]  
  - **Input**: Source code + any library constraints  
  - **Output**: Idiomatic translated code + notes on behavior differences  

- **Design Pattern Suggestion**
  - **Goal**: Choose a clean structure for a design problem  
  - **Input**: Problem description + current code  
  - **Output**: Recommended pattern + code skeleton + trade-offs  
