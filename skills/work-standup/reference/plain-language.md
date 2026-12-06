# Plain language: the client update

Part of `work-standup`. Read it when the audience is the default (client).

Write as a speaker who explains the work to a room of people who do not write code.
The reader must know in 10 seconds what is done, what is next, and what you need from them.

- Start each item with the result and why it matters to the business or
  the user. Then say what the team did.
  Example: "If the server breaks, the shop data can now come back. We
  tested a full recovery."
- Use everyday words. Do not write a commit hash, a branch name, a step
  name, a file name, or a tool name. Say what the thing does.
  Example: "Litestream to R2" becomes "a live copy of the data in online storage".
- Write short sentences in the active voice, with 1 idea in each. Say "we" for the team.
- Write each blocker as a need: what is needed, who gives it, and what it
  unlocks. Example: "We need a web address for the shop. When you choose
  one, we can turn on the secure padlock in the browser."
- Write a risk as a fact with its effect. Do not alarm and do not hide.
- Keep the honesty rules. Plain words must not make a claim stronger than
  the client word in "Status words".
- Leave out internal detail: review rounds, process failures, records that
  disagree. Put them in "For the team" when `detail=on` is set.
