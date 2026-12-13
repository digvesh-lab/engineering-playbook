# Risk

Part of `work-route`. The rules in `work-route` and the `work-flow` contract have priority.

A task is high risk if it touches one of these:

- authentication, authorisation, sessions, secrets, cryptography
- money: payments, billing, pricing, tax
- data: schema changes (also a new field in a running system), migrations,
  deletes, bulk updates
- concurrency, locks, queues, retries, caches
- a public API, a shared library, or code with many callers, when the
  change alters what a caller sends, gets, or sees
- an area that memory marks as fragile or as the location of a repeated bug

This is not high risk by itself. It is high risk if it also touches an
item above:

- a read, a search, or a report that changes no stored data

`work-assess` records `risk: low | high` and the reason. The reason names
the item of the list that applies, with a `file:line`. "Touches data" is
not a reason. If you are not sure, record `high`.
