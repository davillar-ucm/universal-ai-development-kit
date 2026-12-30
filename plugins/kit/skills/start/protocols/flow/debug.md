# Flow: debug

For a failure that somebody has seen and whose cause is not clear after a first look. It is not a method to search for unknown bugs: for that, use `/code-review` on a path.

## 1. One command that fails

Before any theory, get a command that fails with the exact symptom that was reported: a test, a request, a script with real input. A nearby failure is a different bug. Hide secrets in what you show.

If it does not fail every time, raise the rate before you look for the cause: repeat it, run it in parallel, add delays, fix the clock and the random seed. If it only fails in one place, compare versions, settings and data with a place where it works.

If nothing reproduces it, stop. Say what you tried and ask for what is missing: access, a log, a recording, or permission to add temporary logging. Do not present a guess as a fix.

## 2. The cause

- Follow the wrong value back to where it is created. That is where the fix goes, not where the symptom shows.
- With several components, record what enters and leaves each one in a single run. That tells you which one to open.
- If it used to work, `git log` and `git bisect` are faster than reading.
- Change one thing per attempt, and undo what did not help.

After three failed fixes, stop. The idea of how this works is wrong, or the design is. Tell the developer what you have ruled out before you continue.

## 3. The fix

1. Turn the command into a regression test, at a level where the real path runs. If no test can reach it, say so: that is a finding.
2. See it fail, fix the cause, see it pass.
3. Run the original case again, not only the test.
4. **Look for what else the same cause broke:** other callers of that code, and data already stored wrong. Repairing stored data is a separate decision. Say how to recognize the affected records and ask.
5. Remove the temporary logging.

Report the cause in one sentence, the evidence, what else it affected and what remains to be decided.

---
Ideas adapted from [Matt Pocock's skills](https://github.com/mattpocock/skills), [superpowers](https://github.com/obra/superpowers) and [agent-skills](https://github.com/addyosmani/agent-skills), all MIT. Reviewed on 2026-12-29.
