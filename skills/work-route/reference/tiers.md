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

A `mechanical` slice that returns `needs-decision`, fails its tests 2
times, or gets a blocking finding goes up 1 tier (see "Change of tier" below).

## Change of tier

Start on the tier in the table. Change the tier only on a signal.

Go up 1 tier when:

- an attempt failed and you have no new hypothesis
- 2 attempts on the same tier failed
- a review found a blocking finding in code from that tier
- an agent says that it is not sure, or returns `needs-decision` on a technical point
- a scout result conflicts with other evidence

Go down 1 tier only for mechanical work in a later round. Never move the
reviewer down. Record each change and its signal in the state file. Do not
go up because a task feels important. Do not stay on a tier that fails.

## Cost settings

| Setting | Effect |
| ------- | ------ |
| `cost=balanced` (default) | the table |
| `cost=cheap` | each `strong` cell in the small and medium columns becomes `standard`; the floors and the high-risk column do not change |
| `cost=best` | the assess verdict, propose, build, and review use `strong` for each size; scouts stay on `fast` |

- One step: `build.model=strong`, `review.model=standard`. This has priority over the table.
- If a user setting puts a high-risk part below the table's tier, follow
  Honesty: say the risk, ask one time, then do what the user decides.
- With `cost=best`, or when `strong` failed on a high-risk part, use `top` if the map has it.
