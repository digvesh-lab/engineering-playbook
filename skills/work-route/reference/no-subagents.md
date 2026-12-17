# No subagents

Part of `work-route`. The rules in `work-route` and the `work-flow` contract have priority.

Some hosts do not run subagents, or do not let a subagent use its own
model. The `flow-` subagent definitions can also be missing: an installer
that installs only skills does not install them.

1. Say one time, at the start of the run:

   > This session has no `flow-` subagents. The run continues in one
   > thread. Two things are weaker: no routing by tier, and no independent
   > review. Recommendation: for `small`, `low` risk work, continue. For
   > `medium` or `large` work, or `high` risk work, install the subagents
   > (`install.sh --agent <host>` in the playbook repository) or use a host
   > that has subagents. If you continue here, the review step asks for a
   > new thread.

2. Record `routing: not active (<reason>)` in the state file.
3. Do the steps in the main thread.
4. Before each step, name the tier from the table: "Next step: propose.
   Recommended effort: `<effort>`. Switch the effort and reply `continue`,
   or reply `continue`." If the current effort is correct, say nothing.
5. The review follows "Who reviews" in `work-review`: in the same thread
   only for `small`, `low` risk work; in a new thread for other work.
6. `ship` on auto opens a draft PR when the review was not independent (see
   `work-ship`).
7. Obey each token rule that does not need a subagent.
