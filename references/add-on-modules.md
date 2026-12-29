# Add-on Modules

Add a module only after a real need is identified and the user confirms the proposed creation
or registration. Prefer registering an equivalent existing project practice over introducing a
parallel one.

## Decision Records

Suggest a Decision Record when a confirmed choice is hard to reverse or future work would
naturally ask why another viable option was not chosen. Without an existing register, use:

```text
docs/decisions/
  INDEX.md
  0001-short-title.md
```

The index lists number, title, status, relationship, and link. A record is a decision-time
snapshot: context, alternatives, conclusion, consequences, and any review condition. It does
not replace current principles or detailed history. Existing projects keep one active decision
location unless a confirmed migration changes it.

## Archive

Reuse an existing archive index. Otherwise, when authorized, create `docs/archive/README.md`
at the first real archive event. The index records path,
status, reason, replacement or no-replacement, archive time, and a brief reading cue. Valid
statuses are `deprecated`, `superseded`, `archived`, and `deleted-reference`. Preserve historical
content and keep its location traceable. Once enabled, routine archive upkeep follows
[file maintenance](record-routing.md#file-maintenance).

## Subagent Workflow

Use real subagents when independent perspective or parallel work materially improves the
result. Give workers the active project constraints and distinct scopes. Choose who merges
shared records and check the latest content before merging. Reviewers receive primary evidence
and acceptance criteria without a proposed verdict. Resolve disagreement against that evidence
or surface the unresolved decision. One-off collaboration can remain
in the reply. Create a durable review artifact only when the user confirms that traceability or
reuse is worthwhile.

## Hooks and Coding Guidance

Hooks are appropriate when a recurring, observable problem can be meaningfully prompted or
guarded by a real tool mechanism. They need a disable or rollback path. Coding guidance is for
project-specific engineering practice; register existing guidance first, and do not make it a
default requirement for non-code projects.
