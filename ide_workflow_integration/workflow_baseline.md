# Workflow Baseline

## Current IDE Setup
- **IDE**: Visual Studio Code 1.151.1 on Windows 11
- **AI assistants**: GitHub Copilot Chat (built into VS Code, Free plan) for inline suggestions and chat; Claude Code extension; Claude in the browser for explanations and reviews
- **Extensions**: Claude Code, Live Server (HTML preview)
- **Runtimes and tools**: Python 3.15.2, Node.js v24.19.0, Git 2.55.0
- **Execution environment**: Holberton sandbox (Ubuntu terminal opened from the intranet), where code is run, tested and pushed
- **Quality checks**: run by hand in the terminal (pycodestyle for Python, semistandard for JavaScript, gcc -Wall for C), then the Holberton checker on the intranet

## Current Workflow
1. Read the task on the intranet.
2. Write or generate the code, usually with AI help, and paste it into the sandbox with heredocs (cat > file << 'EOF').
3. Run the file and the style checks by hand.
4. Commit and push with Git, entering a GitHub token at every push.
5. Run the Holberton checker, read the failure, fix, and push again.

## Pain Points
- **Copying code into the terminal**: long files are pasted into the sandbox by hand; pasted tabs, wrong indentation or a missing end marker break the file, and YAML or Python indentation errors are hard to see in a terminal.
- **Setting up every new sandbox**: each new sandbox needs git config, a fresh clone and the token again before any work starts.
- **Feedback only after pushing**: strict checkers fail on small format details (a missing README, a quote not wrapped in a paragraph, a shorthand CSS property, an OpenAPI keyword), and these are only discovered after commit, push and check.
- **Manual testing and linting**: tests and style checks are typed by hand every time; nothing runs automatically on save or before a commit.
- **Binary files**: images and large generated files cannot be pasted into the terminal and must be uploaded through the GitHub website, followed by a git pull.

## Productivity Metrics
Measured from the Git history of holbertonschool-ai4devs on 2026-12-28:

| Metric | Baseline |
| --- | --- |
| Commits in the last 7 days | 12 |
| Commits in the last 30 days | 16 |
| Active coding days in the last 30 days | 4 |
| Average time per task (time between consecutive commits in the same session) | 7 minutes |
| Fix commits after a failed check (last 30 days) | 1 |
| Bug fix turnaround after a failed checker | about 10 to 15 minutes (read the error, fix, push, re-check) |
| Average task completion with AI help (observed in recent projects) | about 10 to 20 minutes per task |

## Baseline Summary
Most of the time lost is not in writing code but around it: moving code into the sandbox, setting up the environment, and waiting for the checker to reveal format problems. These are the first targets for AI and automation in the IDE.
