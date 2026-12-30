# Scalability

For an application that slows down or fails when more people use it, or that has to be ready for a known volume. If it fails with one user too, it is a bug: `flow/debug.md`.

Nothing is optimized without a measurement that points to it. Most applications need the first two or three steps and none of the rest.

## 1. Measure, and agree on a target

Measuring needs no permission. Changing the project waits for the spec: what fails, at what load, what you would change first, and the target.

"Many users" is not a target. Propose the numbers and put them first in the spec, as decisions:

- how many requests per second, or how many people at the same time, and doing what
- the longest acceptable time for the 95th percentile, and the share of errors that is tolerable
- how much data there will be in a year
- where it runs, how many copies, and what may be spent

Then reproduce the problem at that load, on a copy filled with the data expected in a year. With little data, a missing index does not show. Write down the 50th, 95th and 99th percentiles, the errors, the requests per second, and **what runs out first**: processor, memory, database connections, locks, disk, or another service. That is the only thing worth fixing now.

Tell apart the three symptoms, because each has a different cause: slower and slower, errors under load, and wrong data. Look for the third one on purpose: two people buying the last seat at the same time.

## 2. Database

| Look for | How | Take care |
|---|---|---|
| Queries inside a loop | Count the queries of one request. If the number grows with the rows, that is it | |
| Missing indexes | The query plan of the slowest ones, with realistic data. On an empty table every plan looks good | Each index slows writing down. Create it without locking the table |
| Results without a limit | Lists and exports that load everything | Paging by position gets slower towards the end. Continue from the last id |
| Connections | Copies of the application × pool size, against the maximum of the database | A larger pool is often slower. With PgBouncer, some modes break prepared statements or session locks |
| Long transactions | A call to another service inside a transaction | |

## 3. Cache

Only for something that is read much more than it changes, and that step 2 could not make fast enough. Write down four things before you add it: what is stored, how long, what deletes it when the data changes, and what happens if someone sees the old value.

The key includes everything that changes the answer: user, language, permissions. A missing one shows a person someone else's data. When a popular entry expires, only one request should calculate it again.

## 4. Work outside the request

For what the user does not need to wait for: emails, reports, images, calls to slow services.

- A job can arrive twice. Running it again must not repeat the effect.
- Retries have a limit and a growing, random wait. Without the randomness, everything retries at the same moment.
- What fails every time goes to a separate queue, and someone gets a warning. Without the warning, it is a place where work disappears.
- The queue has a maximum. Decide what happens when it is full.

## 5. Load test

On the developer's own environment, or one they name. Never against production or somebody else's service without their explicit yes. Replace payments, emails and external services with test versions.

[k6](https://github.com/grafana/k6) by default, because its thresholds decide whether the run passes: turn the targets of step 1 into thresholds. [Locust](https://github.com/locustio/locust) if the team works in Python. Installing either needs a yes. For a small check, a short script in the project's language is enough.

- Use a fixed arrival rate, not a fixed number of users waiting for an answer. With the second, a slow server receives fewer requests and the result looks better than it is.
- Mix the actions in the proportion of real use, writing included, and with different data in each request.
- Go up in steps to the target, hold it, and then continue until it breaks. The breaking point tells how much margin there is.
- Check that the machine that sends the load is not what runs out first.

Change one thing at a time and repeat the same test. Undo what does not improve the number.

## 6. More copies

When one machine is well used and does not reach the target. Before adding the second one, look for what lives inside the process: sessions, locks, counters, caches, uploaded files, scheduled jobs that would now run twice, and open WebSockets. Each one moves to a shared place or gets an owner.

Protect it from what is above the target too: a time limit on every call, a maximum of requests in progress, and a quick refusal when it is full. Refusing some keeps the rest working. Accepting all of them brings everybody down.

## Report

One table with the target, before and after, under the same load. Then what was changed, what runs out next and at what load, and what the test did not cover: a laptop is not production.

## If the project needs more

Single skills from [wondelai/skills](https://github.com/wondelai/skills), one at a time, because each is long: `release-it` for failures and deployments, `ddia-systems` for data across several machines, `system-design` for sizing a new system, `high-perf-browser` for the network. To install one:

`npx skills add wondelai/skills@5702729f134fbaeb290d59ef438f561826affcb1 --skill <name> -a claude-code`

---
Sources: Google SRE on [objectives](https://sre.google/sre-book/service-level-objectives/) and [overload](https://sre.google/sre-book/handling-overload/), [Use The Index, Luke](https://use-the-index-luke.com/), [PgBouncer](https://www.pgbouncer.org/features.html), AWS on [caching](https://builder.aws.com/content/3K9TeXp6strMiJ4vhakpRD7BQWO/caching-challenges-and-strategies), [retries](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter) and [idempotency](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/), k6 on [thresholds](https://grafana.com/docs/k6/latest/using-k6/thresholds/) and [arrival rate](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/), and [The Twelve-Factor App](https://12factor.net/processes). Our own wording. Reviewed on 2026-12-30.
