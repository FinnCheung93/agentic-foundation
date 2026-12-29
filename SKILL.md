---
name: agentic-foundation
description: >-
  Initialize, incrementally upgrade, or extend a lightweight project foundation for
  long-running human-agent work. Use when the user wants to 打地基, 初始化项目地基,
  create or maintain AGENTS.md, a project map, docs/foundation, decision records,
  archive, hooks, subagent workflow, or coding guidance. Do not use for writing PRDs,
  Specs, plans, architecture, QA/TDD workflows, or implementation work itself.
metadata:
  short-description: Initialize or evolve a project foundation
  version: v2.2.0
  updated: 2026-12-29
---

# Agentic Foundation

Create a small, living documentation foundation that helps people and agents orient,
continue work, preserve decisions, and evolve project practice without turning every
project into a process system.

## Choose One Mode

- **Initialize** a new project with the default structure.
- **Sync / upgrade** an existing foundation incrementally.
- **Extend** an existing foundation with a confirmed optional module.

For discussion or assessment only, analyze without writing.

## Shared Boundaries

- Establish the target, mode and write scope from the request and context. Ask only about
  unresolved choices that affect the outcome or permission to act.
- Preserve existing content and project conventions. Never silently overwrite, move, delete,
  or create a module outside the authorized scope.
- Work from the target project's entrance, even when launched from its parent. On first
  contact, read the active project principles and apply them to the work and acceptance
  criteria. Use the map for orientation and state for continuity.
  Reuse valid work and evidence. Recheck changed, missing or uncertain inputs.
- Keep claims, completion statements, and modifications proportionate to their evidence and
  scope. Do not weaken validation merely to obtain a pass.
- Prefer the smallest action that addresses the actual issue after understanding its impact.
- Keep the default structure lean. New modules or automation need a real continuing purpose
  and user authorization; use established project locations for routine file organization.

## Initialize

Read [default structure](references/default-structure.md). Reuse known purpose, risks and
working preferences. Ask only for missing information that matters. Pass the known values
as separate arguments in both runs, omitting unknown options. Preview first:

```text
python scripts/init_foundation.py <target_dir> --project-name "<name>" --purpose "<purpose>" --risks "<risks>" --preferences "<preferences>" --language zh --dry-run
```

If the preview is conflict-free and initialization is authorized, rerun without `--dry-run`.
Use `--create-target` only when the user explicitly wants the target directory created.
Check the generated overview and principles against the supplied facts. On conflict, preserve
the other writer's work and inspect any reported leftovers before retrying.
If an existing entrance or map predates Foundation, preview a merge with its current content.
With approval, use a separate empty directory for generation and apply only the agreed
additions to the project. Never clear a conflict to make initialization pass.

## Sync / Upgrade

Read [migration policy](references/migration-policy.md) and [record routing](references/record-routing.md).
Compare each active core file with its template for the requested changes. Preview the
incremental changes before writing. A check or assessment stops at the preview.
An explicit sync or upgrade authorizes only the described
incremental scope. Preserve user additions and project-specific rules; high-risk migrations,
overwrites, irrecoverable deletion, new modules, conflicts, and scope expansion require explicit confirmation.

## Extend

Read [add-on modules](references/add-on-modules.md). Explain the problem, the proposed
artifact or registration, how it will be used, and its review or stopping condition. Create
or change the module only after the user has authorized that addition.

## Record and Evolve

Use [record routing](references/record-routing.md) to maintain the affected materials. When a
correction or successful practice can improve future work, fix the source within scope or
propose the change. Check the effect on the next comparable task.

## Verify

Check the affected project files against the request, including the active principles path
and any local additions. For changes to the Skill itself, use [validation](references/validation.md)
and run the local validator and relevant dry-run / generated-artifact checks. For a substantial
change, use independent review or forward testing when it can uncover a meaningful risk; fix
or surface P0/P1 findings before declaring completion.

When initializing or syncing from above the project, flag that future sessions there may
miss its entrance. Suggest opening the project root or naming its `AGENTS.md` at handoff.
For recurring parent-level work, offer a one-line pointer to the targeted child's entrance.
Never edit a parent or global instruction file without separate authorization.

Finish with what changed, what was verified, and any decision still needed.
