# Images with Codex

Use Codex for every new or edited raster image. Diagrams, simple icons drawn in SVG, existing SVG logos, charts and page layouts are made in code instead.

- One to three images, from the project folder:

  ```bash
  codex exec --skip-git-repo-check -s workspace-write -C '<folder>' '<prompt>. Save it as <name>.png in the current directory. Do not change any other file. Reply with only the file name.' </dev/null
  ```

- To edit or follow a reference, add `-i '<image path>'` before the prompt's options end with `--`: `codex exec ... -i 'ref.png' -- '<prompt>'`.
- Four or more, or while other parts are being built: one Orca worker with `--agent codex`.
- The prompt says: subject, style, colors, exact text if any, proportions, and where it will be used. Include the project's brand rules when it has them.
- Look at every result before using it: text spelled correctly, brand colors, no odd hands or objects. Ask Codex for one correction when it fails.
- Optimize the final file for its use and keep it inside the project.
- Do not send private client data or photos of real people without the user's approval. If Codex is signed out or out of quota, say so and stop; do not switch to another service.
