---
description: How to manage git branches and research checkpoints
---

# Git Policy

1. Verify the repository, current branch, base and exact scope. Never work directly on `main`. The current development branch is `develop`; do not create an alternate `dev` branch to resolve a naming mismatch.
2. Follow [Rule 42](../rules.md) for research checkpoint publication. Follow the [branch safety rules](../rules.d/49-github-branch-safety.md) for branch creation and history protection. Other pushes require explicit approval.
3. Stage exact reviewed paths, never blindly use `git add .`. If a Svelte/Vite watcher generates relevant files, allow it at least two seconds to settle before staging and verify the resulting diff. On Windows run Git commands separately.
4. Never run interactive `gh pr create`. Use a compare link or an explicitly non-interactive PR command when separately authorized.
5. If an accidental commit lands on `main`, keep it local. Preserve it and report the incident; do not rewrite shared history.
