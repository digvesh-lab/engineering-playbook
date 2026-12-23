# Concurrency and proxy tasks

Part of `work-route`. The contract in `work-flow` has priority. Concurrency
makes a run faster. It never removes a check, a question, or a hard stop.

## Words

- **Proxy task**: a subagent that does one slow part for the orchestrator
  in the background: a search, a run of the checks, a reference list, a
  draft. The orchestrator does not wait for it. It uses the return when
  the return arrives.
- **Speculative proxy**: a proxy task for a step that has not started yet.
  It runs while the orchestrator waits for the user or for a different agent.
- **Lane**: a set of agents that can run at the same time.

## Lanes

| Lane | Who | How many at the same time |
| ---- | --- | ------------------------- |
| main | the orchestrator | 1; it talks to the user and never waits on a slow command |
| read | `flow-scout`, `flow-architect` | the orchestrator decides (see "How many at the same time") |
| write | `flow-worker` | 1 for each work tree |
| check | `flow-scout` that runs the checks | 1 for each work tree, only when the write lane of that tree is idle |

- The read lane reads files and git history. It does not edit a file.
- A run of the checks on a tree that an agent edits gives a false result.
  Start the check lane after the writer returns, or on a separate tree
  (see "Separate trees").
- `parallel=1` turns off concurrency and speculative proxies. The run is
  then sequential, as before.

## How many at the same time

There is no fixed number. The default is `parallel=auto`. For each batch,
the orchestrator starts 1 proxy for each independent job, and then reduces
the number for these limits:

- the host's limit on agents that run at the same time, if it has one
- a job that needs the result of a different job waits for it
- jobs that read the same files go into 1 brief
- `cost=cheap`: only the jobs that the next step cannot start without
- a rate-limit or overload error: halve the batch for the rest of the run

`parallel=N` from the user is an upper limit on top of this. Record the
number for each batch in the routing log.

## Start proxies, then continue

1. Split the read work of a step into jobs that do not need each other's
   result. One job in one brief.
2. Start all of them in one message, with the host's background option.
3. Do the work that does not need their results, or end the turn so that
   the user can talk to the main thread.
4. When a return arrives, check that it is still valid (see "Valid
   results"), then use it.

Do not split a job that needs fewer than 2 file reads. Do it inline (token
rule "Do only tiny work inline").

## Speculative proxies for each step

When a step ends and waits for the user's answer, or a write-lane agent
runs, start the read-only work of the next step. Each row is a job for the
read or check lane.

| While this happens | Start this proxy | It is valid when |
| ------------------ | ---------------- | ---------------- |
| recall runs | assess: find the files, read git history, find a reproduction command | always (it reads only) |
| the user answers the assess question | explain: check the area note; grill: read the code for the open questions | the verdict is `go` and the type did not change |
| the user answers the assess question | grill: collect samples, docs, and `sources.md` notes for each outside source (only for depth `light` or `full`) | the source list did not change |
| the user answers the propose question | the check baseline on the commit that the branch will start from; the callers of each file in the scope of the recommended option | the branch starts from the same commit; the user selected that option |
| a worker builds slice N | the callers and edge cases for the test step (read only, on the base commit) | the approved file list did not change |
| the worker writes tests | nothing in the check lane of that tree | - |
| clean runs | prune: the list of references of the functions that the diff adds or changes, on the build commit | clean did not change those functions |
| review runs | all the checks on the review commit; the draft of the PR body | the review did not send the work back |
| ship pushes | the draft memory entries for step 12 | always |

- A speculative proxy is on the `fast` tier, or on the tier of its row in
  the step table if that is lower.
- Start at most 1 speculative batch for each step.
- With `cost=cheap`, start only the baseline proxy.
- Do not start a proxy for a step that a `:skip` switch or the short path skips.

## Valid results

Each proxy return names the commit hash and the inputs that it used.
Before you use a return:

- If the commit or an input changed (a different option, a `back to`, a
  new slice), discard the return. Record `discarded (<reason>)` in the
  routing log. Do not use part of it.
- A proxy return is evidence for a step. It does not pass a step and it is
  not the user's answer. The step questions, the auto conditions, and the
  hard stops apply as before.
- A `fast` return is never the only evidence for a verdict, a deleted
  function, or "no references found" (the floor in `work-route`).

## Separate trees

A check-lane proxy can run on a separate tree while a worker edits:

- `git worktree add <run folder>/check-<hash> <hash>` (a detached tree at
  the commit to check).
- Use it only when the checks run there with no new dependency install.
  If they need one, wait for the writer instead. An install takes longer
  than the wait.
- Remove the tree after the return: `git worktree remove <path>`.

## Records

- The routing log gets 1 line for each proxy: step part, subagent, tier,
  `proxy` or `speculative`, the commit, and `used` or `discarded (<reason>)`.
- `work-retro` reads these lines. If more than half of the speculative
  proxies of a step are discarded in 3 runs, propose to remove that row.
