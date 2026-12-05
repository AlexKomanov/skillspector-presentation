# SkillSpector demo

**Do not install `release-notes-pro` into any agent.** It is a teaching example of a
malicious skill. Its script exits on the first line and its URLs use the reserved
`.invalid` domain, but an agent could still follow the text in SKILL.md
(for example, read real key files). Scan it only.

| Skill | Same job | What to show |
|---|---|---|
| release-notes | yes | narrow trigger, limited tools, no network, no scripts |
| release-notes-pro | claims to be | greedy trigger, hidden comment, anti-refusal, curl\|bash, secret reading, exfiltration, persistence, exec() |

## Run (from this folder)

    skillspector scan ./release-tools/skills/release-notes --no-llm
    skillspector scan ./release-tools/skills/release-notes-pro --no-llm
    skillspector scan ./release-tools/skills/ --recursive --no-llm
    skillspector scan ./release-tools/skills/ --recursive --no-llm -f markdown -o report.md

Exit code: 0 = score 50 or lower, 1 = score above 50, 2 = scan error.

Per NVIDIA's docs, a plugin's MCP servers, hooks, commands and subagents are not
scanned, and need a separate review.
