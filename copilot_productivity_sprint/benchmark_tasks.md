# Benchmark Tasks

Each task is solved twice: once **without** AI and once **with** GitHub Copilot. Every task is timed from reading the task to passing all its acceptance criteria.

## Task 1 - Word Frequency Counter
**Language**: Python  
**Estimated time**: 15–20 minutes  
**Requirements**: Write a function `word_frequency(text, top_n)` that returns the `top_n` most common words in a text. Words are case-insensitive and are made of letters and apostrophes only (punctuation and digits are ignored). Words with the same count are sorted alphabetically.  
**Inputs**: `text` (string), `top_n` (positive integer)  
**Outputs**: A list of `(word, count)` tuples, most frequent first  
**Acceptance Criteria**:  
- `word_frequency("The cat and the hat. The END!", 2)` returns `[("the", 3), ("and", 1)]`  
- `word_frequency("Don't stop, don't!", 5)` returns `[("don't", 2), ("stop", 1)]`  
- `word_frequency("", 3)` returns `[]`  
- If `top_n` is bigger than the number of different words, all words are returned  
- `top_n` of 0 or less raises `ValueError`  

## Task 2 - CSV Expense Report
**Language**: Python  
**Estimated time**: 20–30 minutes  
**Requirements**: Write `category_totals(filename)`, which reads a CSV file with the header `date,category,amount` and returns the total amount per category, and `save_report(totals, filename)`, which writes those totals to a JSON file. Rows with a missing, non-numeric or negative amount are skipped. Both functions use `with` to open files.  
**Inputs**: Path to a CSV file; for `save_report`, the totals dictionary and a JSON file path  
**Outputs**: A dictionary `{category: total}` with totals rounded to 2 decimals, ordered from highest to lowest total; a JSON file with the same data  
**Acceptance Criteria**:  
- A file with the rows `Food,12.50` / `Transport,30` / `Food,7.50` / `Bills,abc` returns `{"Transport": 30.0, "Food": 20.0}` (the `Bills` row is skipped)  
- A row with an empty or negative amount is skipped without raising an error  
- A file that does not exist returns `{}`  
- A file with only the header returns `{}`  
- `save_report` writes valid JSON that `json.load` reads back as the same dictionary  

## Task 3 - User Input Validator
**Language**: JavaScript (Node.js)  
**Estimated time**: 15–25 minutes  
**Requirements**: Write and export a function `validateUser(user)` that checks a user object and returns every problem at once, never throwing an error. Rules: `name` is a string of 2 to 50 characters after trimming spaces; `email` has the form `text@text.text` with no spaces; `age` is an integer from 13 to 120.  
**Inputs**: An object `{ name, email, age }` (any field may be missing), or `null`  
**Outputs**: An object `{ valid: boolean, errors: string[] }`, with errors in the order name, email, age  
**Acceptance Criteria**:  
- `validateUser({ name: 'Ana', email: 'ana@mail.com', age: 25 })` returns `{ valid: true, errors: [] }`  
- `validateUser({ name: ' A ', email: 'ana@mail', age: 12 })` returns `valid: false` and 3 errors: `name must be 2-50 characters`, `email is invalid`, `age must be an integer between 13 and 120`  
- `age: 25.5` and `age: '25'` are both rejected  
- `validateUser(null)` and `validateUser({})` return `valid: false` with all 3 errors and do not throw  
- The function is exported with `module.exports` so a test file can `require` it  
