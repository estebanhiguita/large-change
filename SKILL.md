---
name: large-change
description: "Use before the first edit of a large or delicate code change: several deliverables, new features with open decisions, stored data or migrations, auth or secrets, payments, public contracts, concurrency, releases or dependencies. Also when the user asks to work in parallel, split work among agents, plan, brainstorm, or says 'planea', 'hagamos un plan' or 'lluvia de ideas'. Not for small, clear fixes."
---

# Large change

## 1. Agree on the result

- Read the relevant code first. Answer from it what you can.
- State the goal, what is out of scope, and how we will know it works.
- Ask only about decisions that belong to the user, one at a time, with your recommendation.
- When there is a real fork, compare two or three approaches briefly and pick one.

## 2. Plan in small deliveries

- Split the work into deliveries the user can review and use separately. Each has its code, tests and docs together.
- Order them so the riskiest assumption is proven first.
- Show the plan in a few lines and wait for approval when it involves an open decision, existing data, security, money or something public. Otherwise continue.
- When the work will span sessions, keep the plan and progress in one file in the repository, `docs/plans/<name>.md`, unless the project already has a place for it.

## 3. Choose how to run it

| The work | Mode | Who does it |
|---|---|---|
| Two or more deliveries that share no files and do not wait for each other | Parallel | Orca workers: read `parallel.md` next to this file |
| Each step needs the previous one, the files are shared, or it is one hard problem | Sequence | This session, one delivery at a time |
| Raster images: photos, illustrations, banners, mockups | Images, inside either mode | Codex, always: read `images.md` next to this file |

- If the user asks for parallel, use it when the parts are independent. Otherwise, use sequence for parts so small that this session would finish them all in a few minutes: starting, merging and reviewing agents costs more than it saves.
- When in doubt, use sequence. Mixed work is common: shared base in sequence, then the independent parts in parallel.
- Tell the user the mode and the reason in one line.
- If you were started as a worker for one part, do only that part: do not split it again and do not make a progress page. If you were started to lead the whole change from another chat, skip the page too and report progress to that chat.

## 4. Show progress

Show the short progress page with the approved plan, after each delivery or merge, when something blocks, and at the end. Run this one command with your data, then do what it prints. Do not design the page yourself or replace it with a table.

```bash
python3 ~/.claude/skills/large-change/progress.py '{"title": "Tienda: inventario y facturas", "mode": "parallel", "reason": "No comparten archivos",
 "steps": [{"name": "Base común", "stage": "base", "status": "done", "who": "Opus", "note": "12 pruebas pasan"},
           {"name": "Inventario", "stage": "parts", "status": "doing", "who": "Sonnet"},
           {"name": "Unir y probar", "stage": "join", "status": "todo"}],
 "next": "Unir inventario", "needs_you": ""}'
```

- `mode`: `parallel` or `sequence`. `status`: `done`, `doing`, `todo` or `blocked`. `stage` (parallel only): `base`, `parts`, `join` or `review`.
- Write its texts in the user's language, in plain words. Write an apostrophe inside them as `'\''`. Mark `done` only what you checked.

## 5. Build each delivery

- Write the test that describes the behavior, run it and see it fail for the expected reason. Then write the code and see it pass.
- For a bug, reproduce it and find the cause before changing code.
- If there is no way to test it automatically, say so and check it another way.
- Before changing existing data, make a backup, try it on a copy, and explain how to go back.
- Reuse what the project already has. Do not add things nobody asked for.

## 6. Prove it

- Before calling it done, review your own diff looking for what breaks it: similar cases elsewhere, letter case, empty values, retries, two things at once. Add a test for each realistic one.
- Format only the files you changed, and check `git diff --stat` for unrelated changes.
- Run the full test suite once, not several copies in parallel. Then use the real thing: open the page, call the endpoint, run the command.
- Check that behavior nobody asked to change still works.
- For data, security, money, concurrency or public contracts, ask a fresh subagent to review the diff against the goal, without telling it your conclusion. Fix what it can reproduce, and have those fixes reviewed once more.

## 7. Close

- Report what works and how you checked it, what was not checked, and the next delivery.
- Commit, push or publish only when the user asked for it.
