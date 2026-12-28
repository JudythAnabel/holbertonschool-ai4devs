# AI Configuration

## Assistant
- **GitHub Copilot Chat**, built into VS Code 1.151.1 (Free plan): inline suggestions and chat.
- Configuration lives in this folder; open `ide_workflow_integration` as the VS Code workspace so the settings and prompt files are picked up.

## Configuration Files

| File | Read by | Purpose |
| --- | --- | --- |
| `settings.json` | VS Code / Copilot | Enables Copilot per language, editor rules per language, and instructions for code generation, tests, reviews and commit messages |
| `.copilot-settings.yaml` | People and reviewers | The same policy in one readable file: language rules, workflows and privacy rules |
| `.github/copilot-instructions.md` | Copilot Chat | General rules added to every chat request |
| `.github/prompts/code-review.prompt.md` | Copilot Chat | Code review workflow, run with `/code-review` |
| `.github/prompts/generate-docs.prompt.md` | Copilot Chat | Documentation workflow, run with `/generate-docs` |

To apply `settings.json` in VS Code, copy it to `.vscode/settings.json` in the workspace, or paste its keys into the user settings (`Ctrl+Shift+P` → **Preferences: Open User Settings (JSON)**).

## Language-Specific Rules

| Language | Style guide | Indentation | Line length | Tests | Copilot |
| --- | --- | --- | --- | --- | --- |
| Python | pycodestyle (PEP 8) | 4 spaces | 79 | unittest | On |
| JavaScript | semistandard | 2 spaces | 80 | Jest | On |
| C | Betty | tabs | 80 | gcc -Wall -Werror -Wextra | On |
| Markdown | – | – | – | – | On, trailing spaces kept (line breaks) |
| Plain text, .env | – | – | – | – | **Off**, to avoid sending secrets |

These rules are enforced in two ways: the editor (`[python]`, `[javascript]`, `[c]` blocks in `settings.json`: tab size, spaces or tabs, rulers), and Copilot (`.github/copilot-instructions.md`, so generated code follows the same style).

## Specialized AI Workflows

### 1. Code Review (`/code-review`)
- **When**: before every commit.
- **How**: select the code (or nothing, for the whole file), open Copilot Chat (`Ctrl+Alt+I`), type `/code-review`.
- **Output**: a table of issues with line, severity and suggested fix, ordered bugs → security → performance → style, and an Approve / Request changes verdict.
- **Gap it closes**: format and logic problems that the Holberton checker used to reveal only after pushing.

### 2. Documentation Generator (`/generate-docs`)
- **When**: when a file is finished.
- **How**: open the file, type `/generate-docs` in Copilot Chat.
- **Output**: docstrings for every module, class and function, plus a README section with usage.
- **Gap it closes**: missing docstrings (pycodestyle / checker failures) and missing README files.

### 3. Test Generation and Commit Messages
- **Tests**: Copilot Chat → **Generate Tests** uses `github.copilot.chat.testGeneration.instructions` (unittest for Python, Jest for JavaScript).
- **Commit messages**: the sparkle button in the Source Control panel uses `github.copilot.chat.commitMessageGeneration.instructions` (imperative mood, under 72 characters).

## File Hygiene Settings
- `files.trimTrailingWhitespace` and `files.insertFinalNewline`: avoid style failures (except in Markdown, where two trailing spaces mean a line break).
- `files.eol: "\n"`: Linux line endings, so files written on Windows run the same in the sandbox.
