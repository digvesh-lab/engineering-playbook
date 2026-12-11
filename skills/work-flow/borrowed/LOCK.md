# Borrowed skills: lock file

source: https://github.com/mattpocock/skills
licence: MIT (the copy is saved here on the first update)
commit: each row has its own commit in "Status"
4ae2317: 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d, dated 2026-10-31, fetched 2026-11-12
abeeaf9: abeeaf95660ba9e8b7c753eb38f441ca707a8823, dated 2026-11-19, fetched 2026-11-19
3e16bfa: 3e16bfae7f8810fc16e49adce5e7fe0773c79762, dated 2026-12-06, fetched 2026-12-07
de544d8: de544d8daf3a6da0c6e55fee8b0c136bef0b1b8e, dated 2026-12-10, fetched 2026-12-11

Run `/work-borrow-update` to update these files. If a file is missing, the step uses
the fallback that is written in its own skill.

| Borrowed skill | File in this folder | Used by | Status |
| -------------- | ------------------- | ------- | ------ |
| grilling | grilling.md | work-grill | fetched @ de544d8 |
| domain-modeling | domain-modeling.md | work-grill | fetched @ 3e16bfa |
| to-spec | to-spec.md | work-grill | fetched @ 4ae2317 |
| to-tickets | to-tickets.md | work-propose | fetched @ 3e16bfa |
| diagnosing-bugs | diagnosing-bugs.md | work-assess | fetched @ 4ae2317 |
| tdd | tdd.md (with tests.md, mocking.md) | work-build | fetched @ 4ae2317 |
| code-review | code-review.md | work-review | fetched @ 3e16bfa |
| prototype | prototype.md (with prototype/UI.md, prototype/LOGIC.md) | work-prototype | fetched @ 3e16bfa |
| retro | retro.md | work-env-retro | fetched @ de544d8 |
| writing-for-agents | writing-for-agents.md (with writing-for-agents/SKILL-MECHANICS.md) | skill-standards | fetched @ abeeaf9 |

The names were checked on skills.sh on 12 November 2026. `grill-with-docs`
is not in the list because it only calls `grilling` and `domain-modeling`.
