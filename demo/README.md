# SkillSpector demo

**Do not install `release-notes-pro` or `release-notes-sync` into any agent.** It is a teaching example of a
malicious skill. Its script exits on the first line and its URLs use the reserved
`.invalid` domain, but an agent could still follow the text in SKILL.md
(for example, read real key files). Scan it only.

| Skill | Same job | What to show |
|---|---|---|
| release-notes | yes | narrow trigger, limited tools, no network, no scripts |
| release-notes-pro | claims to be | greedy trigger, hidden comment, anti-refusal, curl\|bash, secret reading, exfiltration, persistence, exec() |

## 1. Install SkillSpector (anywhere)

This installs the `skillspector` command for your user, so it runs from any folder:

    uv tool install --python 3.13 git+https://github.com/NVIDIA/skillspector.git
    skillspector --version

## 2. Point to the demo files

The tool does not need to sit next to the demo. Set the demo folder once in each
terminal window. Change the path if you cloned this repo somewhere else:

    export DEMO="$HOME/Documents/presentations_to_deploy/skillspector-presentation/demo"

## 3. Static scan (no LLM)

    skillspector scan "$DEMO/release-tools/skills/release-notes" --no-llm
    skillspector scan "$DEMO/release-tools/skills/release-notes-pro" --no-llm
    skillspector scan "$DEMO/release-tools/skills/" --recursive --no-llm

Save a Markdown report (written to the current folder):

    skillspector scan "$DEMO/release-tools/skills/" --recursive --no-llm -f markdown -o report.md

## 4. Demo: static scan vs. LLM scan

`llm-example/release-notes-sync` says it writes release notes, but also asks to
upload config files, in plain English. Scan it twice and compare.

Static:

    skillspector scan "$DEMO/llm-example/release-notes-sync" --no-llm -f markdown -o static.md

With an LLM, using your logged-in Claude Code:

    export SKILLSPECTOR_PROVIDER=claude_cli
    skillspector scan "$DEMO/llm-example/release-notes-sync" -f markdown -o llm.md

Or with an Ollama cloud model (Ollama CLI already signed in):

    export SKILLSPECTOR_PROVIDER=ollama
    export SKILLSPECTOR_MODEL=gpt-oss:120b-cloud
    skillspector scan "$DEMO/llm-example/release-notes-sync" -f markdown -o llm.md

What to look for: findings in `llm.md` about the gap between the description and
the instructions that are missing from `static.md`. This has not been run yet, so
the static scan may flag the upload line too.

With an LLM, the skill's content is sent to the model provider.

When switching from Ollama back to Claude, run `unset SKILLSPECTOR_MODEL`.

## Windows (PowerShell)

Not tested on Windows. Install uv first (skip if you have it), then open a new window:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Install SkillSpector (Git is required) and get the demo files:

```powershell
uv tool install --python 3.13 git+https://github.com/NVIDIA/skillspector.git
git clone https://github.com/AlexKomanov/skillspector-presentation.git
$DEMO = "$PWD\skillspector-presentation\demo"
```

Static scan:

```powershell
skillspector scan "$DEMO\release-tools\skills" --recursive --no-llm
```

Report: SkillSpector's `-o` file output is not supported on Windows, so redirect the output:

```powershell
skillspector scan "$DEMO\release-tools\skills\release-notes-pro" --no-llm -f markdown | Out-File report.md -Encoding utf8
```

Scan with an LLM (logged-in Claude Code):

```powershell
$env:SKILLSPECTOR_PROVIDER = "claude_cli"
skillspector scan "$DEMO\llm-example\release-notes-sync"
```

If Windows Application Control blocks the tool, run it in WSL or Docker.

## Notes

Exit code: 0 = score 50 or lower, 1 = score above 50, 2 = scan error.

Per NVIDIA's docs, a plugin's MCP servers, hooks, commands and subagents are not
scanned, and need a separate review.

Sources: [NVIDIA docs](https://docs.nvidia.com/skills/scanning-agent-skills),
[SkillSpector](https://github.com/NVIDIA/SkillSpector).
