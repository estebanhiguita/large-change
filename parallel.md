# Parallel work with Orca

The user chose these models for each role. If the project or bot has its own rule for roles, follow that one.

| Role | Model | Start with |
|---|---|---|
| Plan, shared base, merging | The current session | - |
| Write one part | Sonnet 5.6 | `--agent claude --model claude-sonnet-5-6` |
| Search or repetitive mechanical work | Haiku 5.5 | a subagent with `model: haiku` |
| Final review | Fable 5.2 | `--agent claude --model claude-fable-5-2`, read-only |
| Images | Codex | `images.md` |

1. **Split by business area or feature**, not by layer: orders, payments, customers. Each part owns its files; write the list. If two parts need the same file, it belongs to the base or the parts are not independent.
2. **Base first.** Finish and commit what they share: types, data schema, contracts, dependencies and test fixtures.
3. **Start three to five workers at most**, one per part, each in its own worktree. Load the `orchestration` skill and use its commands. Group small parts instead of adding workers.
4. **Each worker's spec** has the goal, the files it owns, the contracts it must not change, how to test it, and the limits: commit locally, no push, run only its own tests, one test process at a time, report what was not checked.
5. **Merge one part at a time** and run the full tests after each merge. If it fails, fix that merge before the next one.
6. **Review once at the end** with someone who did not write it, giving the goal and the diff, not your conclusion. Send each author one message with all the confirmed problems of their part, and ask them to update their branch from the merged one first. Then merge the fixes as in step 5, reading each diff. Repeat the review, only over the fixes, when they touch existing data, security, money, concurrency or a public contract; otherwise say they had no second review.
7. **Clean up** only the worktrees you created, after their work is merged and with the user's approval.

End your turn while workers run; Orca wakes you when one reports. If Orca is not available, use subagents with `isolation: "worktree"` and the same rules.
