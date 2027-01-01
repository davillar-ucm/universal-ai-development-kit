# Flow: deliver

For work that leaves the developer's computer. Pushing, opening a pull request, merging and deploying each need the developer's yes, unless the request already gave it.

## Branch

Files that were never committed exist nowhere else. Do not delete, stash or overwrite them, and do not remove a worktree that contains them, without an answer about those files. If there is no answer, keep them and say where they are.

## Pull request

- **With `/ship`,** on GitHub with its CLI, or on GitLab, Bitbucket or Azure DevOps with a token. It commits, pushes, opens the pull request, reviews it and follows it. Only the developer can type it. Show them `git status` first, because it can commit every file that is not committed, and it only looks for secrets in file names. In a public repository it does not commit: do it before, on a branch.
- **Without it:** `git push -u origin <branch>`, then the official `github` plugin if it is connected, or the link that GitHub prints after the push.

Write the description for someone who has not seen the work:

1. the problem, in plain words
2. the solution, and the decisions a reviewer could question
3. how it was checked, and what could not be tested

Do not merge without a person's approval. If the pull request has been open for a long time, check first that it is still needed.

## Production

Agree on these before the deploy, not after:

- **How to go back:** the exact command or switch, who runs it and how long it takes. If a migration cannot be undone, say so now.
- **When to go back:** which signal, and from what value.
- **Order:** changes to stored data must work with the old code and the new code while both are running.
- **What stays switched off** until it is checked.

During the first hour: the main user path tried by hand, new kinds of errors, response time compared with before, and logs arriving. Report what you saw and what you had no access to.

---
Ideas adapted from [superpowers](https://github.com/obra/superpowers), [agent-skills](https://github.com/addyosmani/agent-skills) and, for the pull request, [tstack](https://github.com/t3dotgg/tstack), all MIT. Reviewed on 2026-12-29.
