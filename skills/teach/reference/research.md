# Research: where to get each fact

Part of `teach`. Read at step 4.

## Sources, in order

| Need | First source | If it is not available |
| ---- | ------------ | ---------------------- |
| How the project uses it | the code: `file:line`, manifest, lock file | none: this source is required |
| Current API and internals of a library | a docs server (for example Context7): resolve the library, then fetch the docs for the project version | web search for the official docs, then fetch the page (see "Search tools") |
| Internals of a general concept | the specification, the original paper, or the official docs | a well-known technical article; mark it "secondary" |
| History and versions | the changelog, release notes, and the project's blog | web search: "history of <concept>", talks, conference posts |
| Recent changes and direction | release notes of the last 12 months, the roadmap, RFCs, open proposals | web search with the current year |
| Use cases and who uses it | the official "users" or "case studies" page | web search for engineering blog posts |
| Trade-offs and alternatives | official comparison pages, benchmarks with their method | engineering blog posts; give both sides |

If a source is not available, use the next one. Say in the lesson which
source types were not available.

## Search tools, in order

1. A semantic web search server (for example Exa): search, then fetch.
2. If it is not installed, the host's own web search and web fetch tools.
3. If the host has no web tool, write the lesson from the code and the
   model's knowledge. Mark each claim from model knowledge "from training,
   unverified". Tell the user which tools were missing.

## Videos and blogs to learn more

Find 3 to 6 resources for section 9:

- 1 to 3 video tutorials or conference talks (for example on YouTube).
  Prefer talks by the authors and videos from the last 3 years.
- 2 to 3 blog posts or written tutorials: an introduction and a deep dive.
- For each one, record the title, the URL, the author or channel, the year,
  and the level (new, basic, or expert).
- Give only URLs that a search or fetch returned. Do not write a URL from memory.

## Search rules

1. Describe the page that you want, not keywords. Example: "release notes
   that explain why <library> 2.0 changed its build step".
2. Send independent searches together.
3. Fetch the full page when the search summary does not give the fact.
4. Prefer primary sources: docs, specifications, changelogs, papers, and
   talks by the authors.
5. Record the URL and the date that you checked it for each source.
6. If 2 sources disagree, give both and say which one is newer.
7. Stop when each lesson section has a source. Do more than 8 searches only
   if a section is still empty.

## Version check

- Compare the project version with the latest release.
- If the project is 1 major version or more behind, add a "Newer versions"
  note to section 7 of the lesson. Say what changed and whether it matters
  for this project.
