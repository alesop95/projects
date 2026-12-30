# template-claude-developing

Memory, documentation and version-control system for projects built with Claude Code and Codex.

- **Repository**: [alesop95/template-claude-developing](https://github.com/alesop95/template-claude-developing)
- **Technologies**: Claude Code, Codex, Markdown, Python, PowerShell, shell POSIX
- **Period**: 06/2026 - ongoing

An agent such as Claude Code or Codex forgets everything when the session closes. This template keeps what is needed to start again inside the project's own repository: current state, decisions, technical notes and working rules. It installs into the `.claude` folder through one of two prompts, one for a new project and one for a project that already has code and git history. It dates from June 2026 and runs in about forty repositories, mine and at work, including most of the ones described on this site.

## A document that knows when it is out of date

Agents write plenty of documentation and nobody rereads it. So every technical note carries two facts at the top: the commit it was last checked against, and the code paths it describes. `verifica-schede.py` asks git about those paths only and reports which notes are stale; the `sync-context` skill then proposes an edit to the affected section. Regenerating everything would have been simpler, but it would have wiped out manual corrections and produced diffs no one reads.

The comparison has five blind spots, listed in the skill itself. The nastiest is a note that was already wrong when it was anchored: no later change will ever flag it, so it has to be reread against the code.

```mermaid
flowchart TD
  T["Template and<br/>its git history"] --> A["allinea-dal-template.py"]
  A --> V{"Does the merge lose or double lines?"}
  V -->|"no"| P["Project .claude folder"]
  V -->|"yes, with local lines"| M["Conflict,<br/>settled by hand"]
  M --> P
  P --> CC["Claude Code"]
  P --> K["codex-parita.py"]
  K --> CX["Codex"]
  P --> S["Notes anchored<br/>to a commit"]
  G["Project code"] --> W["verifica-schede.py"]
  S --> W
  P --> L["Lessons log"]
  L -->|"two filters"| T
```

## Updating thirty copies without trampling them

Projects receive files, not a dependency, so they stay readable and keep working even if the template disappears. The price is that any copy may have been edited in place. `allinea-dal-template.py` looks up the local file's hash in the template's git history. If it is there, the copy is an old untouched version and gets updated. If not, someone changed it, and it takes a three-way merge whose base has to be guessed.

In September 2026 a run over thirty-five projects doubled a paragraph in two of them and lost a fix in a third, all reported as clean merges. The base chosen was the most similar version, and it failed in two directions: too recent, it hid a fix; too old, it added one that was already there. For those files no other historical version gave a correct result either, and the true ancestor cannot be observed. The tool now counts the lines the result loses and the lines it duplicates, and tries the other bases. If none passes, it takes the new version when the copy has no lines of its own, and otherwise declares a conflict. When the thirty-five projects were measured again, 49 files in nine of them changed classification.

## A rule without a check is a hope

That is the title of a section in the standard, which came out of one week in which three unrelated problems led to the same conclusion. One was a documentation rule that had been written, restated and brought up again, to no effect. Where breaking a rule is expensive and silent, a tool verifies it when the work is closed. The checks themselves are tested by putting the defect back. That is how it emerged that two of the five pre-commit checks always exited with code zero, even while listing the files that needed fixing.

A person always confirms commits and pushes: they run `chiudi`, read the file list and the message, and answer.

## What each instruction costs

Rules loaded at every start take up context before a word is typed, and the more there are, the less each one is followed. The template therefore caps instructions at 100,000 characters per project and 15,000 per rule; as of 29 December 2026 it uses 81,372. When it had climbed to 95,226 in October, the answer was to split the rule from the case that produced it. The rule is always loaded; the case sits in a file opened only when the rule is up for discussion. Guidance that matters only in certain situations became skills, 22 of them, which the agent opens when the situation arises. Optional capabilities, from anonymisation to audio transcription, live in a 113-entry catalogue and are switched on per project.

## Limits

Claude Code and Codex read the same source, and a matrix of 29 features states the mechanism and the test for each. Two differences remain: Codex runs a new hook only after a person approves it, and its non-interactive mode does not trigger the end-of-session cleanup.

Tests run on GitHub Actions, on Ubuntu and Windows, at every push. Until December the Linux part was run by hand, and the first four automated runs failed. What is missing is a measurement of the same work done with and without the system: that it pays off is my experience of using it, on my own projects. And the thing that has grown fastest is the template itself, whose README is now over 130,000 characters long.
