# Evals

They answer two questions: does the router start when it should, and does the result get better than without the kit. They are for whoever maintains the kit. Using the kit does not run them.

| Folder | What it checks |
|---|---|
| `reference/` | Seven requests, from changing a text to an app from scratch: which protocols are read, and the quality of the answer with and without the kit |
| `activation/` | Whether the router starts by itself. Five turns, and nothing to edit |
| `simplicity/` | Five small projects where it is easy to write too much, or to fix only what the request names |
| `fixtures/` | The projects that the cases start from. Their faults are there on purpose |

## Run them

Each run is a real session on your account. Start with one run per case and a ceiling, from the root of the repository:

```bash
claude plugin eval plugins/kit --tag reference --model opus --runs 1 --max-cost-usd 8 \
  --scaffold --keep-temp --no-publish \
  --allow-tools Write Edit "Read(//<absolute path of this repository>/plugins/kit/skills/**)"
```

- `--scaffold` copies the project of the case into the empty folder of each run.
- Without the `Read` rule the router starts but cannot open its protocols. On Windows, `C:\repos` is written `//c/repos`.
- For `activation`, add `--ablation none`, leave out `Write Edit`, and repeat it with each model.
- To load the cases without running any: `claude plugin eval plugins/kit --case none --no-publish`. `No eval cases found` means that all of them load. A broken one is named with its error.

## What they do not show

- They grant no shell, so nothing is executed. What the code does has to be checked afterwards, in the folders that `--keep-temp` leaves.
- The score does not tell a plan from a finished change. In `coupon-payments`, `mobile-app` and `site-down` the kit stops to ask, while plain Claude may already have built it. Read both answers.
- Four rubrics ask for things that the protocols also ask for: `business-rules-are-asked`, `decisions-are-asked`, `recommends-one` and `says-what-it-decided`. They can favor the kit.
- Each case is one request in a new session. They say nothing about a long session with several tasks, which is how the kit is meant to be used.
- One run per case only shows large differences. Repeat before believing a small one.
- Graders marked `with-only` describe how the kit works. They do not count in the comparison.
