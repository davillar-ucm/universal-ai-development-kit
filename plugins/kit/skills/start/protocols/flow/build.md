# Flow: build, check and review

For any change that is not trivial. Login, permissions, payments and personal data need more care than the simplicity rule below: there, completeness wins.

## Before the first edit

Find what the change reaches: callers, tests, settings, documentation, and data already stored in the old shape. A new column or field needs an answer for the records that exist today.

If the code you are about to change has no tests, first write one that records what it does now, right or wrong.

## The simplest complete change

1. Cover everything the request asks for with as little new code as possible.
2. Take the first option that fully works: code already in the project, the language or platform, a package already installed, new code.
3. Add no options, layers or packages for needs that nobody has mentioned.
4. Keep validation, error handling, permissions, accessibility and tests. Handle bad input even when the request does not mention it.
5. If both a small and a large version make sense, ask. If nobody can answer, build the small one and say so first.

Skip this rule when the developer asks for something complete or for several alternatives, or when Ponytail is active (`PONYTAIL MODE ACTIVE` in the context).

## Tests

New logic that can fail gets a test that would catch the failure. Prove it once: see it fail for the reason you expect, not for a typo or a missing import. If the code came first, break the code for a moment and see the test fail.

## While you build

Problems you find outside the task go on a list for the final report. Do not fix them on the way.

For long work without supervision, the developer can set `/goal` with a condition that a command can prove. It only sees the conversation, so print the result of each check.

## Check

One check of the finished work, with evidence that matches each claim:

| Claim | What proves it |
|---|---|
| It works | The app running and the behavior observed. `/verify` does this |
| The bug is fixed | The original symptom, tried again |
| It works with existing data | A run on data created before the change |
| Nothing else broke | The complete test suite, compared with its result before the change |
| It does what was asked | Each requirement of the spec, with where it is met |

Look at your own diff for checks that became weaker: skipped tests, looser assertions, disabled lint rules, lower thresholds, errors caught and ignored. Restore them or explain them.

## Review

A look by someone who has not seen the work. In a large change, propose it in the spec, so that the developer's yes covers it. In a medium one, offer it at the end.

- **Against the request:** a new subagent that receives only the spec and the diff. It checks every requirement and case, reports gaps that affect the result, and skips style.
- **Against bugs:** `/code-review`.

Check each finding against the callers, the guards and the tests before you accept it. Report defects that were already there separately. A review with no findings is a valid result. Fix once and check the fixes. Two rounds at most.

## Final report

Start with the result and the decisions you took alone. Then what changed, the evidence, what you left out, what you saw and did not touch, and what you could not check.

---
The simplicity rule adapts ideas from [Ponytail](https://github.com/DietrichGebert/ponytail). The rest, from [superpowers](https://github.com/obra/superpowers) and [agent-skills](https://github.com/addyosmani/agent-skills). All MIT. The test before touching old code comes from Michael Feathers. Reviewed on 2026-12-29.

Optional, only if the developer wants more than these notes:

- **A complete method:** superpowers. One method, never several. It adds a fixed cost to every session, and independent tests found similar results at a higher cost. `claude plugin install superpowers@claude-plugins-official --scope local`
- **A large area without tests:** the skill [`working-with-legacy-code`](https://github.com/wondelai/skills), by wondelai (MIT). `npx skills add wondelai/skills@5702729f134fbaeb290d59ef438f561826affcb1 --skill working-with-legacy-code -a claude-code`
