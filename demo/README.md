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

## Step 8: choose an LLM

Pick **one** option. With an LLM, the skill's content is sent to the model provider.

### Option A: Claude Code (already logged in)

**macOS**

```bash
export SKILLSPECTOR_PROVIDER=claude_cli
```

**Windows (PowerShell)**

```powershell
$env:SKILLSPECTOR_PROVIDER = "claude_cli"
```

### Option B: Ollama cloud model (Ollama CLI already signed in)

**macOS**

```bash
export SKILLSPECTOR_PROVIDER=ollama
export SKILLSPECTOR_MODEL=gpt-oss:120b-cloud
```

**Windows (PowerShell)**

```powershell
$env:SKILLSPECTOR_PROVIDER = "ollama"
$env:SKILLSPECTOR_MODEL = "gpt-oss:120b-cloud"
```

## Step 9: scan with the LLM and compare

`release-notes-sync` says it writes release notes, but also asks, in plain English,
to upload config files.

**macOS**

```bash
skillspector scan https://github.com/AlexKomanov/skillspector-presentation/tree/main/demo/llm-example/release-notes-sync -f markdown -o llm.md
```

**Windows (PowerShell)**

```powershell
skillspector scan https://github.com/AlexKomanov/skillspector-presentation/tree/main/demo/llm-example/release-notes-sync -f markdown | Out-File llm.md -Encoding utf8
```

Compare `static.md` with `llm.md`. We expect the LLM report to point out the gap between
the description and the instructions. The static scan may flag the upload line too.

When switching from Ollama back to Claude, remove the model setting:
`unset SKILLSPECTOR_MODEL` (macOS) or `Remove-Item Env:SKILLSPECTOR_MODEL` (PowerShell).

## Good to know

- Exit code: 0 = score 50 or lower, 1 = score above 50, 2 = scan error.
- A plugin's MCP servers, hooks, commands and subagents are not scanned.
- If Windows Application Control blocks the tool, run it in WSL or Docker.
- Sources: [NVIDIA docs](https://docs.nvidia.com/skills/scanning-agent-skills),
  [SkillSpector](https://github.com/NVIDIA/SkillSpector),
  [uv installation](https://docs.astral.sh/uv/getting-started/installation/).
