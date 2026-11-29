# Task 6 — real subagent exchange

**Parent → `explore` subagent** (quick, read-only):

> Quick audit only (read-only). In the AI4SE_Labs_2026 repository, compare the Week_08_Dissecting/Assignments task briefs to currently present deliverables. Report in 3-6 concise bullets which artifacts exist and which require a student's screenshot or personal answer. Do not change files. This is the actual Task 6 demonstration, so give a factual response.

**`explore` subagent → parent** (excerpt from its response at the time of the audit):

> **Tasks 1, 2, 4:** A slash command and review profile exist at `.opencode/commands/assignment-check.md` and `.opencode/agents/coursework-review.md`. The requested **student screenshots** of system-prompt, command, and profile edits are absent.
>
> **Tasks 3, 5:** Both `AGENTS.md` files and the Task 3 explanation exist, as does a repository skill: `.opencode/skills/assignment-evidence/SKILL.md`.
>
> **Task 9 and bonus 10:** `opencode.json` exists, but no separate redacted configuration submission is present in Task 9. The bonus requires the **student’s own** workflow description and figure; neither is present.

The excerpt abbreviates the absolute workspace paths from the subagent's message; the observations reflect the files as they stood when the audit ran.

Verification: The `explore` subagent returned the quoted audit in this session without modifying files.
