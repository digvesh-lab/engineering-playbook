# Build slices, change of tier, cost settings

Part of `work-route`. The rules in `work-route` and the `work-flow` contract have priority.

## Build slices

High risk raises the tier of the decisions (verdict, design, review). It
does not put all of the build on `strong`. Before the build, split the
approved file list into slices and label each in the state file:

- `mechanical`: the approved design leaves no decision. Wiring, modules,
  DTOs, schemas, controllers and delegates, docs, and tests for behaviour
  that the test plan names.
- `judgment`: a new rule or algorithm, logic that writes or deletes data,
  concurrency or retries, a prompt change, or a slice where the design
  left a question open. If you are not sure, label it `judgment`.

A `mechanical` slice starts on `fast`. If it returns `needs-decision`,
fails its tests, or gets a blocking finding, it goes up 1 tier (see "Change
of tier" below). The tests are the check that makes low effort safe here.

## Change of tier

Start on the tier in the table. Change the tier only on a signal. With the
default map, a change of tier changes only the effort, on the same model.
Above `strong` is `top`: `xhigh` effort, or the `top` model of the map.

Go up 1 tier when:

- an attempt failed and you have no new hypothesis
- 2 attempts on the same tier failed
- a review found a blocking finding in code from that tier
- an agent says that it is not sure, or returns `needs-decision` on a technical point
- a scout result conflicts with other evidence

Go down 1 tier only for mechanical work in a later round. Never move the
reviewer down. If the builder goes to `top`, the reviewer goes to `top` too. Record each change and its signal in the state file. Do not
go up because a task feels important. Do not stay on a tier that fails.

## Cost settings

| Setting | Effect |
| ------- | ------ |
| `cost=balanced` (default) | the table |
| `cost=cheap` | each `strong` cell in the small and medium columns becomes `standard`; the floors, the high-risk column, and the review of the short path do not change |
| `cost=best` | the assess verdict, propose, build, and review use `strong` for each size; scouts stay on `fast` |

- One step: `build.model=strong`, `review.model=standard`. This has priority over the table.
- If a user setting puts a high-risk part below the table's tier, follow
  Honesty: say the risk, ask one time, then do what the user decides.
- With `cost=best`, or when `strong` failed on a high-risk part, use `top`. With the default map, `top` is always there: it is `xhigh` effort on the session model.

## Why one model

The tiers change effort, not model, because a smaller model that writes
code or decides costs more in total: the main thread reads its work again,
review finds more, and the retry is paid on top. Evidence (2026):

- Anthropic, "Optimizing for cost and intelligence": the frontier model at
  `low` effort solved as many SWE-bench Pro tasks as the mid model at its
  default, for about 7% more per solved task. Small-model coding subagents
  were "an alternative to lowering effort, not better". The model alone at
  lower effort won each time when the work was one dependent chain.
- RouteMatrix (arXiv 2612.09311): model routers solved fewer tasks than the
  best model of the pool, at no lower cost.
- A small model in an agent loop wrote invented command output and longer
  answers, and cost 3 to 14 times more per verified fix (Fiddler AI, 2026).

A smaller model is still acceptable for read-only work that has no
decision, through the `models:` map. The `fast` floor in `work-route`
applies to it.
