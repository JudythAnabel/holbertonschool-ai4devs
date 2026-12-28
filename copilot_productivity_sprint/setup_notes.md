# Setup Notes – Copilot Productivity Sprint

## Environment

| Item | Version / Details |
| --- | --- |
| Operating system | Windows 11 (Microsoft Windows NT 10.0.26300.0), x64 |
| IDE | Visual Studio Code 1.151.1 (commit 533c1dd) |
| AI coding assistant | GitHub Copilot Chat, built into VS Code 1.151.1 (inline suggestions + chat) |
| Copilot plan | GitHub Copilot Free |
| Python | 3.15.2 |
| Node.js | v24.19.0 |
| Git | 2.55.0.windows.3 |
| Time tracking | Phone stopwatch (start / stop per task) |

## Extensions

| Extension | Publisher | Purpose |
| --- | --- | --- |
| GitHub Copilot Chat (built-in) | GitHub | AI code completions and chat (the assistant tested in this sprint) |
| Claude Code | Anthropic | Second AI assistant, not used during the timed sprint |
| Live Server | Ritwick Dey | Local server to preview HTML pages |

## Setup Steps

1. Opened Visual Studio Code and checked the version with `code --version`.
2. Opened the Extensions panel (`Ctrl+Shift+X`) and searched for **GitHub Copilot**.
3. Found that the original **GitHub Copilot** extension is marked as **deprecated**, with the message to use **GitHub Copilot Chat** instead.
4. Found that **GitHub Copilot Chat** has no Install button because it now ships **built into VS Code**: it provides both the inline (grey "ghost text") suggestions and the chat panel, and it is updated together with VS Code.
5. Signed in with my GitHub account from the Copilot icon in the status bar (**Sign in to GitHub** → authorize in the browser → return to VS Code).
6. Checked the plan from the Copilot status bar menu.
7. Listed the installed tools and extensions from PowerShell:
   ```powershell
   code --version
   code --list-extensions --show-versions
   python --version
   node --version
   git --version
   [System.Environment]::OSVersion.VersionString
   ```

## Verification

- **Inline suggestions**: created `test.py`, typed `def is_palindrome(text):` and pressed Enter; Copilot proposed the function body in grey text, accepted with `Tab`.
- **Chat**: opened Copilot Chat with `Ctrl+Alt+I` and asked it to explain the function; it answered in the panel.

## Sprint Rules (how the comparison will be run)

- The same tasks are solved twice: first **without** AI, then **with** Copilot.
- For the manual run, Copilot is turned off from the Copilot status bar menu (**Disable / Snooze completions**), and the chat is not opened.
- Each task is timed with a stopwatch from reading the task to passing its tests.
- For each run I record: time, lines of code, tests passed, and number of errors fixed.

## Issues and Notes

- **Deprecated extension**: searching "GitHub Copilot" shows the old extension as deprecated, which is confusing at first; the working assistant is the built-in **GitHub Copilot Chat**.
- **No separate version**: because Copilot Chat is built in, `code --list-extensions` does not list it, and it has no version of its own to install; its version follows VS Code (1.151.1).
- **Account required**: Copilot does nothing until you sign in with GitHub; the Free plan has a monthly limit of completions and chat messages, which is enough for this sprint.
