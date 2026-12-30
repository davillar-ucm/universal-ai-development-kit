# Council

Five independent opinions and an anonymous review, for a decision that is costly to undo: the architecture, the data model, a provider, a public interface, stopping a product.

It is no guarantee of a better answer. In published tests, several agents often do no better than one well-asked question. What it adds is different information and different jobs, so that an objection appears before the decision and not after.

**Skip it** when the choice is easy to undo, or when a fact or a quick test would settle it. Then recommend an option, and say what would change your mind.

Being sure of your own answer is not a reason to skip it. Say what you would choose, and let the developer decide whether they want the council.

## 1. Before starting

Find the facts first: the code, the numbers, the constraints. Then send the developer one message and wait for their yes. If you already lean towards an option, open with it and its reason, apart from the question:

- **The question,** neutral: the decision, the real options, including "do nothing for now", and what is at stake. Without your preference.
- **The facts** that everybody will receive, and the ones that are missing. If a missing one could decide it alone, ask for it instead of calling the council.
- **The cost:** six subagents with the model of this session. It takes several minutes and spends several times what a normal answer does. With five reviewers instead of one, eleven.

## 2. Five answers

Launch the five together, in one message, so that none sees another. Each receives the question, the facts and its job:

| Advisor | Job |
|---|---|
| Contrarian | Suppose that each option has failed a year from now. Say how, and which failure is the most likely |
| First principles | Ask whether this is the right question. Reduce it to what is needed, and see whether another option appears |
| Expansionist | Say what each option makes possible later, and what it closes |
| Outsider | Gets only the question in plain words, without the project's facts or name, and opens no files. Says what is surprising, and what a newcomer would ask |
| Executor | Says what would be done on Monday with each option: first step, who, how long, and what blocks it |

Ask all of them for the same shape, in under 250 words: which option, the strongest reason, the assumption that would change the answer if it were false, and what they could not know. They write nothing in the project.

## 3. An anonymous review

Put the five answers in a random order, using a command and not your own choice. Call them A to E, and remove what reveals the job. Give them to one new subagent, with the question and the facts. It does not know who wrote what, or what you think. Ask it for:

- the strongest answer and the one with the largest gap, with the reason
- what the five missed
- claims that have to be checked
- a verdict: where they agree, where they really disagree and why, and which option it would choose

## 4. Close

Check against the project the claims that support the verdict. Then tell the developer:

> **Recommendation:** one option, and how sure it is.
> **They agree on:** …
> **They disagree on:** … and what each side depends on.
> **What all of them missed:** …
> **It would change if:** …
> **First step:** one, small, and easy to undo if possible.

If you do not agree with the verdict, say so and why, apart from it. The developer decides. When they have, write the decision and its reasons where the project keeps them.

## Common mistakes

- Counting votes. Five copies of one model share their blind spots, so agreement is weak evidence and a good objection is strong evidence.
- A question that already contains the answer.
- Hiding the disagreement in order to give a round answer.

---
Method from [llm-council](https://github.com/karpathy/llm-council), by Andrej Karpathy, and its [adaptation for Claude](https://github.com/aiwithremy/claude-skills-llm-council), by Ole Lehmann. Our own wording. The evidence is in the [research](https://github.com/davillar-ucm/universal-ai-development-kit/blob/main/docs/research.md#council). Reviewed on 2026-12-30.
