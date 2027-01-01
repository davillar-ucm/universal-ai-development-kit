# Flow: improve

For a project that works and has gathered weight: code that nobody uses, tests that prove nothing, slow paths, a CI that takes too long. If something fails, use `debug.md`. If it slows down with many users, `scalability.md`.

It ends in a list. Nothing changes until the developer chooses from it.

## 1. Agree on the limits

- **One kind of improvement at a time,** and one folder first. The result of that folder says whether the rest is worth it.
- **The cost.** Reading a whole project spends a lot. Say how many agents and rounds you plan before you start.
- **What needs its own yes:** sign-in and permissions, money, migrations, stored data, and anything that other programs may call.

## 2. Evidence for each candidate

| Looking for | What counts as evidence | What usually proves it wrong |
|---|---|---|
| Code that nobody uses | No path reaches it from any entry point | Names built while running, settings, scheduled jobs, templates, users outside the repository |
| Tests that prove nothing | Break the code they cover, and they still pass | It is the only test of that path, or the history shows that it caught a real failure |
| Something slow or expensive | A measurement, repeated, with realistic data | It is a small part of the total |
| A slow CI | The time of each step in the last runs | The steps share data, so they cannot run at the same time |

No measurement, no proposal. Then give each candidate to a new subagent, with the code and without your reasons, and ask it to prove that you are wrong. Drop what it refutes. What stays in doubt goes on the list as doubtful.

## 3. The list

For each one: what it is, the evidence, what is gained, what could break, and how to go back. Put first what gains most for the least risk. When a round finds nothing new, stop looking.

## 4. The changes

- One improvement for each branch, starting with the smallest.
- Measure before and after in the same way, and show both figures. If it does not improve, undo it.
- Before you remove a test, run the suite several times without changes, to know which ones already fail at random.
- Removing goes in its own commit, apart from any other change.

## Old issues and pull requests

Closing one speaks in the developer's name. Show how many there are, the ones you are least sure about, and the exact text you would post, and wait for the yes. Leave out whatever somebody touched in the last few days, and look at each one again just before closing it.

---
Ideas adapted from a [thread by Theo Browne](https://x.com/theo/status/2136193765660610755), which states no license: none of its text is here. Reviewed on 2027-01-01.
