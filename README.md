# large-change

A [Claude Code](https://claude.com/claude-code) skill for large or delicate code changes: agree on the result, plan small deliveries, choose how to run them, show progress, build with tests, prove it, and close.

It picks one way to run the work:

| The work | Mode |
|---|---|
| Independent parts that share no files | Parallel, with [Orca](https://github.com/stablyai/orca) workers in separate worktrees |
| Steps that depend on each other, or one hard problem | Sequence, one delivery at a time |
| Raster images | Codex, inside either mode |

## Install

```bash
git clone https://github.com/estebanhiguita/large-change.git ~/.claude/skills/large-change
```

Claude Code loads it when a change is large enough. You can also call it with `/large-change`.

## Files

- `SKILL.md`: the method.
- `parallel.md`: roles, models and rules for parallel work.
- `images.md`: how to make images with Codex.
- `progress.py`: turns a short JSON into a collapsible progress page. Python standard library only.

## Good to know

- The models for each role in `parallel.md` are a personal choice. Change them to suit you.
- Labels on the progress page are in Spanish. They are in `LABEL`, `MODE`, `STAGES` and the page template in `progress.py`.
- Without Orca, parallel work falls back to subagents and the progress page is written to a temporary file. Images need the Codex CLI, signed in.

## License

[MIT](LICENSE)
