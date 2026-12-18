# todo

Task files for this project. Each task is one `.txt` file in this folder.

## How it works

1. **Add a task.** Add `todo/<short-name>.txt`, one task per file.
2. **Pick it up.** Take a task and create a branch named after it.
3. **Open a pull request.** Open a PR into `main` that mentions the task file.
4. **Review.** Every PR is reviewed. Nothing is merged into `main` without explicit approval.

## Writing a task file

Plain text. A suggested shape, not a requirement:

```
Goal:       what should exist or change
Context:    why it matters, links, hints
Done when:  how we will know it is finished
```

## Ground rules

- One task per pull request.
- Keep changes small and explain *why*, not just what.
- Never commit secrets. Keys live in `.env`, which is git-ignored.
