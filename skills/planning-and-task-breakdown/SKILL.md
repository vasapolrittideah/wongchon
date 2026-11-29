---
name: planning-and-task-breakdown
description: Breaks the work of a change into ordered tasks for the plan of the build stage, in the format of the plan and GitHub Issue conventions. Use in the build stage when a change has an approved spec and no plan, or when the owner asks for a small change. Use when a task feels too large to start, or when you need to estimate scope.
---

# Planning and Task Breakdown

## Overview

Decompose work into small, verifiable tasks with explicit results and proof. Each task is 1 GitHub Issue and 1 PR, as the [plan](../../docs/conventions/plans.md) and [GitHub Issue](../../docs/conventions/github-issues.md) conventions state. Good task breakdown is the difference between an agent that completes work reliably and one that produces a tangled mess. Every task should be small enough to implement, test, and verify in a single focused session.

## When to Use

- You have a spec and need to break it into implementable units
- A task feels too large or vague to start
- You need to communicate scope to a human
- The implementation order isn't obvious

When NOT to use: A change whose plan the owner already approved. Change its Issues instead, as the Changes rules of the plan conventions state.

## The Planning Process

### Step 1: Enter Plan Mode

Before writing any code, operate in read-only mode:

- Read the spec and relevant codebase sections
- Identify existing patterns and conventions
- Map dependencies between components
- Note risks and unknowns

Do NOT write code during planning. The output is the plan in `docs/plans/<change name>.md` and 1 Issue for each task, as [Output](#output) states, not implementation.

### Step 2: Identify the Dependency Graph

Map what depends on what:

```
Database schema
    │
    ├── API models/types
    │       │
    │       ├── API endpoints
    │       │       │
    │       │       └── Frontend API client
    │       │               │
    │       │               └── UI components
    │       │
    │       └── Validation logic
    │
    └── Seed data / migrations
```

Implementation order follows the dependency graph bottom-up: build foundations first. If 2 tasks change or create the same file, the later task depends on the earlier task, and its Issue gets a `Blocked by` link to the earlier Issue.

### Step 3: Slice Vertically

Instead of building all the database, then all the API, then all the UI — build one complete feature path at a time:

**Bad (horizontal slicing):**
```
Task 1: Build entire database schema
Task 2: Build all API endpoints
Task 3: Build all UI components
Task 4: Connect everything
```

**Good (vertical slicing):**
```
Task 1: User can create an account (schema + API + UI for registration)
Task 2: User can log in (auth schema + API + UI for login)
Task 3: User can create a task (task schema + API + UI for creation)
Task 4: User can view task list (query + API + UI for list view)
```

Each vertical slice delivers working, testable functionality.

### Step 4: Write Tasks

While the PR of the plan is a draft, write each task in full in the plan, as the Tasks rules of the plan conventions state:

```markdown
### Task <number>: <Issue title>

- Result: <lasting effect of the task on main>
- Requirements: <IDs of the requirements of the spec, or a part of its Design>
- Files: <path of each file that the task changes or creates, with (new) after a new file>
- Proof: <checks that prove the result>
- Owner action: <step that only the owner can take, if any>
- Depends on: <earlier tasks that change the same files, or None>
```

After the owner agrees with the tasks, each task becomes 1 Issue with the sections of a task Issue of the GitHub Issue conventions, and the plan keeps only the links to the Issues.

### Step 5: Order and Checkpoint

Arrange tasks so that:

1. Dependencies are satisfied (build foundation first)
2. Each task leaves the system in a working state
3. A checkpoint follows each task whose result a person or a check must see before a later task starts
4. High-risk tasks are early (fail fast)

Write each checkpoint in the Checkpoints section of the plan, as `After task <number>: <result>.`

## Task Sizing Guidelines

| Size | Files | Scope | Example |
|------|-------|-------|---------|
| **XS** | 1 | Single function or config change | Add a validation rule |
| **S** | 1-2 | One component or endpoint | Add a new API endpoint |
| **M** | 3-5 | One feature slice | User registration flow |
| **L** | 5-8 | Multi-component feature | Search with filtering and pagination |
| **XL** | 8+ | **Too large — break it down further** | — |

If a task is L or larger, it should be broken into smaller tasks. An agent performs best on S and M tasks.

**When to break a task down further:**
- It would take more than one focused session (roughly 2+ hours of agent work)
- You cannot describe the result in 3 or fewer sentences
- It touches two or more independent subsystems (e.g., auth and billing)
- You find yourself writing "and" in the task title (a sign it is two tasks)

## Output

- Plan: Write the plan in `docs/plans/<change name>.md` from the template of the plan conventions. It holds the order of the tasks, the checkpoints, the risks, and the open questions, and it links the spec.
- Tasks: Create 1 Issue for each task, in the milestone of the change, with its labels, its `Blocked by` links, and its Project item, as the GitHub Issue conventions state. A small change has 1 Issue and no milestone.
- Check: Run `python3 scripts/check_plan_issues.py <milestone>` before the plan becomes `Approved`, and fix each failure.

Never change the plan or the Issues of another change. If the work belongs to another change, stop and ask the owner.

## Order instead of parallel work

The `build` skill builds 1 Issue at a time, as the Build modes decision of the roadmap states. Order the tasks so that each task can merge before the next one starts:

- Tasks that share files, migrations, or shared state: put the earlier task first, and merge it before the later task starts.
- Tasks that share an interface: start with the task that defines the contract.

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "I'll figure it out as I go" | That's how you end up with a tangled mess and rework. 10 minutes of planning saves hours. |
| "The tasks are obvious" | Write them down anyway. Explicit tasks surface hidden dependencies and forgotten edge cases. |
| "Planning is overhead" | Planning is the task. Implementation without a plan is just typing. |
| "I can hold it all in my head" | Context windows are finite. Written plans survive session boundaries and compaction. |
| "The plan of the other change is stale, I'll just replace it" | Its open Issues may be mid-build in another session. Changing them destroys work state that exists nowhere else. Stop and ask. |

## Red Flags

- Starting implementation without a written task list
- Changing the plan or the Issues of another change without asking
- Task details in the plan after the Issues exist, so the plan and the Issues hold them twice
- Tasks that say "implement the feature" without a result
- Tasks without proof
- 2 tasks that change the same file without a `Blocked by` link
- All tasks are XL-sized
- Dependency order isn't considered

## Verification

Before the plan becomes `Approved`, confirm:

- [ ] Every task has a result and proof
- [ ] Every requirement of the spec belongs to at least 1 task
- [ ] Each pair of tasks that changes the same file has a `Blocked by` link, and `scripts/check_plan_issues.py` passes
- [ ] Each task is 1 Issue that follows the GitHub Issue conventions, and the plan links each Issue in the order of the build
- [ ] No task touches more than ~5 files
- [ ] The plan or the Issues of another change did not change
- [ ] The owner has reviewed and approved the plan
