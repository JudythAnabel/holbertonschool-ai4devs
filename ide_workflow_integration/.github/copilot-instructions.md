# Copilot Instructions

These rules apply to every answer in this workspace.

## General
- Explain the root cause before proposing a fix.
- Prefer the simplest solution that passes the tests; do not add libraries unless asked.
- Never include API keys, tokens or passwords in code or examples.
- Every project folder needs a non-empty README.md.

## Python
- Follow pycodestyle (PEP 8): 4 spaces, lines of 79 characters or less.
- Start scripts with #!/usr/bin/env python3 and add a docstring to every module, class and function.
- Write tests with unittest.

## JavaScript
- Follow semistandard: 2 spaces, single quotes, semicolons, a space before function parentheses.
- Use const and let, never var, and === instead of ==.
- Export functions with module.exports; write tests with Jest.

## C
- Follow the Betty style: tabs, lines of 80 characters or less, at most 5 functions per file.
- Code must compile with gcc -Wall -Werror -Wextra -pedantic -std=gnu89.
