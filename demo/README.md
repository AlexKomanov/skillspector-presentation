# SkillSpector demo: step by step

> **Do not install `release-notes-pro` or `release-notes-sync` into any agent.**
> They are deliberately malicious teaching examples. An agent that follows them could
> read real files such as SSH keys and `.env`. Scan them only.

Follow the steps in order. Where macOS and Windows differ, the step shows both.
Everywhere else the command is the same. These steps have not been run end to end yet.

## Shortcut: ask your AI tool to install it

Give Claude Code (or another AI coding tool) this prompt instead of doing steps 1-3:

```text
Help me install SkillSpector by following https://docs.nvidia.com/skills/scanning-agent-skills#install
Explain each command before you run it.
```

Read each command before you approve it.

## Step 1: check Git

    git --version

If it is missing, install Git first: https://git-scm.com/downloads

## Step 2: install uv

Skip this step if `uv --version` already works.

**macOS**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell)**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then close the terminal and open a new one.

## Step 3: install SkillSpector

    uv tool install --python 3.13 git+https://github.com/NVIDIA/skillspector.git
    skillspector --version

This installs the command for your user, so it works from any folder.
If `skillspector` is not found, run `uv tool update-shell` and open a new terminal.

## Step 4: how to point at a skill

SkillSpector is installed once, and you can run it from **any folder**.
You do not need to move into the skill's folder. Instead, tell the command where the skill is:

- a **GitHub link**, to check a skill before you download it
- a **full path**, for a skill that is already on your computer

## Step 5: scan from GitHub (nothing to download yourself)

SkillSpector fetches the files itself. Use the link to the skill's folder
(`.../tree/<branch>/<folder>`). The commands are the same on macOS and Windows.

The safe skill:

    skillspector scan https://github.com/AlexKomanov/skillspector-presentation/tree/main/demo/release-tools/skills/release-notes --no-llm

The malicious skill:

    skillspector scan https://github.com/AlexKomanov/skillspector-presentation/tree/main/demo/release-tools/skills/release-notes-pro --no-llm

All the skills in the plugin:

    skillspector scan https://github.com/AlexKomanov/skillspector-presentation/tree/main/demo/release-tools/skills --recursive --no-llm

### What the results look like

An illustration of the two ends of the scale.

**You can install:**

```text
 Score           5/100
 Severity        LOW
 Recommendation  SAFE
```

**Do not install:**

```text
 Score           100/100
 Severity        CRITICAL
 Recommendation  DO NOT INSTALL
```

Even with `SAFE`, read the skill before you install it.

A **misleading** `SAFE`: this is the static result for `release-notes-sync`, which asks
to upload config files to a server.

```text
        Risk Assessment
 Score           5/100
 Severity        LOW
 Recommendation  SAFE
```

`SAFE` does not guarantee there is no risk. Read `SKILL.md` yourself before you install,
or scan with an LLM (step 8).

## Step 6: scan a local folder with a full path

To have something local to scan, download this repo into your home folder:

    git clone https://github.com/AlexKomanov/skillspector-presentation.git "$HOME/skillspector-presentation"

Stay where you are and pass the full path. `$HOME` is your home folder,
and these commands work both in the macOS terminal and in PowerShell:

    skillspector scan "$HOME/skillspector-presentation/demo/release-tools/skills/release-notes" --no-llm
    skillspector scan "$HOME/skillspector-presentation/demo/release-tools/skills/release-notes-pro" --no-llm
    skillspector scan "$HOME/skillspector-presentation/demo/release-tools/skills" --recursive --no-llm

For your own skill, replace the path with the full path to its folder, for example
`/Users/<name>/projects/my-skill` (macOS) or `C:\Users\<name>\projects\my-skill` (Windows).

### Scan a zip file

When you get a skill as a file, scan the zip as it is. You do not need to open it yourself.
This repo has an example (it holds `release-notes-sync`):

    skillspector scan "$HOME/skillspector-presentation/demo/llm-example.zip" --no-llm

For your own file, pass the full path to the `.zip`.

## Step 7: save a report

The report is saved in the folder you are in now.

**macOS**

```bash
skillspector scan https://github.com/AlexKomanov/skillspector-presentation/tree/main/demo/llm-example/release-notes-sync --no-llm -f markdown -o static.md
```

**Windows (PowerShell)**: `-o` file output is not supported, so redirect the output.

```powershell
skillspector scan https://github.com/AlexKomanov/skillspector-presentation/tree/main/demo/llm-example/release-notes-sync --no-llm -f markdown | Out-File static.md -Encoding utf8
```

## Scan with an LLM

The static scan is done. A scan with an LLM needs two settings: a **provider** (who runs the model)
and a **model**. With an LLM, the skill's content is sent to the model provider.

SkillSpector has no settings screen. It reads **environment variables** from the terminal:
paste the lines into your terminal and run the scan **in the same window**.
Closing the window removes them.

This demo uses Claude Code (`claude_cli`).

The scanned skill, `release-notes-sync`, says it writes release notes, but also asks,
in plain English, to upload config files.

## Step 8: Claude Code, from start to scan

No API key is needed. SkillSpector uses your Claude Code login.

### 8.1 Install Claude Code

Skip this if `claude --version` already works.

macOS:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Windows (PowerShell):

```powershell
irm https://claude.ai/install.ps1 | iex
```

Then open a new terminal and check:

    claude --version

### 8.2 Log in (a browser window opens)

    claude auth login

### 8.3 Set the provider

macOS:

```bash
export SKILLSPECTOR_PROVIDER=claude_cli
```

Windows (PowerShell):

```powershell
$env:SKILLSPECTOR_PROVIDER = "claude_cli"
```

### 8.4 Set the model: Claude Haiku 5.5

macOS:

```bash
export SKILLSPECTOR_MODEL=claude-haiku-5-5
```

Windows (PowerShell):

```powershell
$env:SKILLSPECTOR_MODEL = "claude-haiku-5-5"
```

### 8.5 Scan

macOS:

```bash
skillspector scan https://github.com/AlexKomanov/skillspector-presentation/tree/main/demo/llm-example/release-notes-sync -f markdown -o llm-claude.md
```

Windows (PowerShell):

```powershell
skillspector scan https://github.com/AlexKomanov/skillspector-presentation/tree/main/demo/llm-example/release-notes-sync -f markdown | Out-File llm-claude.md -Encoding utf8
```

## Step 9: compare the reports

Compare `static.md` (step 7) with `llm-claude.md` (step 8). In our run the static
scan rated this skill `SAFE` (5/100). We expect the LLM report to point out the gap between
the description and the instructions.

## Before you choose another model: check structured output

SkillSpector asks the model for an answer in a **fixed structure** (structured output).
Before you set a model from any provider, check that the model supports it.
Otherwise you may see something like this (shortened):

```text
WARNING [skillspector.llm_analyzer_base] LLM_REQUEST_FAILURE
  {"error_class": "StructuredOutputParseError", ...}
WARNING [skillspector.llm_analyzer_base] LLM structured response validation
  failed for File: release-notes-sync/SKILL.md; retrying in 2.00s (3/3)
```

## Good to know

- Exit code: 0 = score 50 or lower, 1 = score above 50, 2 = scan error.
- A plugin's MCP servers, hooks, commands and subagents are not scanned.
- If Windows Application Control blocks the tool, run it in WSL or Docker.
- Sources: [NVIDIA docs](https://docs.nvidia.com/skills/scanning-agent-skills),
  [SkillSpector](https://github.com/NVIDIA/SkillSpector),
  [uv installation](https://docs.astral.sh/uv/getting-started/installation/).
