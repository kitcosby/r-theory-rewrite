# Police scanner

One book per sweep, book0 -> book24, then wraps to book0.
Range extended from book0–book19 by Kit's ruling on 2026-12-15 (recorded in
scan.log, 2026-12-15 06:12 PT entry): the pointer jumped to book20 so books
20–24 receive their first pass first, then the rotation wraps to book0 and
books 8–19 resume after the wrap. This note is the published range decision
cited by ISSUE_LOG DOC-003.
State: pointer.json {"next": N}. Log: scan.log (one line per sweep).
Runs via the `rewrite-polish-scanner` daily cron; each run reviews bookN only,
fixes polish-level issues, pushes under the standing approval, and advances the pointer.


## Branch state and provenance (observed 2026-11-27)

The repository records do not identify which checkout/branch the
`rewrite-polish-scanner` cron uses or where it pushes. Do not treat either
branch's pointer as authoritative until that scheduler configuration is
checked.

At this observation:

- `site-dist/scanner/pointer.json` is `{"next": 2}`; its log ends with a
  clean book1 sweep on 2026-11-27, with the book1 verification and embed
  checks recorded as passing and no fixes pushed.
- `main/scanner/pointer.json` is `{"next": 6}`; its log ends with the
  book5 sweep on 2026-11-11.
- `WORKFLOW.md` specifies a daily sweep but does not name its checkout branch
  or push target. `docs/architecture.md` describes site-dist as a manual
  mirror/snapshot and reports no sync script in this repository tree.

These observations establish that site-dist contains the newer scanner log
snapshot; they do not establish the cron's configured branch, the canonical
state-of-record branch, or the intended synchronization cadence. Resolve
those questions from the registered cron/task definition and its execution
workspace: record the checkout repository and branch, working directory,
remote/push target, and the run's source revision. Until then, report the
branch authority and sync cadence as **unverified**. No scanner behavior or
schedule is changed by this note.

## Update (observed 2026-12-16)

Since the observation above, every scanner commit has landed on `site-dist`
in this checkout: `0cb1cfc` (book7 polish, 2026-12-15), `e4d1e04` (pointer
jump to book20, Kit ruling), `2176ba2` (book20 polish, 2026-12-16),
`e9b91ac` (book21 polish, clean, 2026-12-17), and `98717dd` (book22
polish, clean, 2026-12-18), and `scanner/pointer.json` on
live `site-dist` now reads `{"next": 23}` (verified 2026-12-18). This establishes site-dist
as the branch the scanner's bookkeeping actually lands on in practice; the
registered cron definition itself has still not been inspected, so the
push-target question above stays open at that level.

## Cron definition verified (2026-12-16)

The registered `rewrite-polish-scanner` cron definition was inspected
directly on 2026-12-16. It resolves the questions left open above:

- Checkout / working directory: `/home/hatch/workspace/r-theory-rewrite`
  (this repository), working branch `site-dist`.
- Each run stages `bookN/index.html` (if changed), `scanner/scan.log`,
  and `scanner/pointer.json` together, commits as
  "Scanner polish: bookN (...)", and pushes with
  `git push origin site-dist`.
- Verification is `git ls-remote origin refs/heads/site-dist` against the
  local HEAD (never `origin` HEAD, which is `main`).
- Cadence: daily at 03:47 in the user's timezone; the pointer advances
  as `{"next": (N+1) % 25}`, matching the book0–book24 range above.

So `site-dist` in this checkout is the scanner's authoritative branch and
state of record; `main`'s older pointer/log are a stale snapshot, not a
competing authority. No scanner behavior or schedule was changed by this
note — it records the definition as registered.
