Living document — update these diagrams when adding features.
# r-theory-rewrite — Architecture

Static documentation site repo for the R Theory rewrite series. Observed: README.md describes a book-by-book, intuition-first rewrite of the R Theory manuscript (Books 0–24 across Volumes 0–V), published as static HTML pages with live Desmos graph embeds and PNG fallbacks, pre-computed math tables, numbered audit scripts, and Python build/injector tooling. No server, no CI, no package manager observed — the repo IS the site plus its audit tooling. Live site named in README: https://kitcosby.github.io/r-theory-rewrite/ (repo has_pages=true observed via API).

Diagram rebuild 2026-12-18 (Wave 2, per diagram-audit-2026-12-18.md Appendix C §2): series scope, live-site URL, Notion actor, database snapshot, published page groups, scanner scope, and compute-pipeline actors corrected at context level; DFD process 8.0 scope cascaded. Grounding notes below carry a dated revision entry for each fix.

## 1. Context diagram (level 0)
```mermaid
flowchart
    E1["Kit researcher"]
    E2["Reader"]
    E3["Lampy forum"]
    E4["Desmos"]
    E5["Drive control docs"]
    E6["R-Theory mirror repo"]
    E7["Manuscript (Google Docs, read-only)"]
    E8["Local audit ledger (theorem_ledger.md)"]
    E9["Notion (PM system of record)"]
    E10["Daily scanner cron (rewrite-polish-scanner)"]
    E11["Laptop math pipeline (Wolfram / Sage / Python via pipeline_client.py)"]
    subgraph BOUNDARY["R Theory rewrite site — system boundary"]
        SYS(["R Theory rewrite site"])
        PUB["Published page groups: book0-book24, appendix-q, works-cited, contents, code, vol5"]
        DB[("R Theory database snapshot — database/ (1,141 theorems, 199 dependency edges, 283 terms)")]
    end
    E7 -->|"source manuscript text (read-only)"| E1
    E5 -->|"control ledger state (read-only)"| E1
    E9 -->|"project board triage state"| E1
    E1 -->|"audit scripts, pages, injector scripts"| SYS
    E1 -->|"compute jobs staged via pipeline_client.py"| E11
    E11 -->|"verified compute results"| SYS
    E10 -->|"daily polish sweep (book0-book24)"| SYS
    E8 -->|"ledger verdicts (claim statuses)"| SYS
    SYS -->|"publishes"| PUB
    SYS -->|"snapshot stored as per-table SQL + reassemble script"| DB
    SYS -->|"published pages (GitHub Pages)"| E2
    E4 -->|"live calculator widgets"| E2
    E2 -->|"comment post/get requests per page slug"| E3
    E3 -->|"comment thread data"| E2
    SYS -->|"research pages (manual backup copies)"| E6
```

## 2. Level-1 data flow diagram
```mermaid
flowchart
    E1["Kit researcher"]
    E2["Reader"]
    E3["Lampy forum"]
    E4["Desmos"]
    E5["Drive control docs"]
    E6["R-Theory mirror repo"]
    E7["Manuscript (Google Docs, read-only)"]
    E8["Local audit ledger (theorem_ledger.md)"]
    E9["Notion (PM system of record)"]
    E10["Daily scanner cron (rewrite-polish-scanner)"]
    E11["Laptop math pipeline (Wolfram / Sage / Python via pipeline_client.py)"]
    P1("1.0 Audit math claims")
    P2("2.0 Generate figure fallbacks")
    P3("3.0 Build site pages")
    P4("4.0 Verify embeds and anchors")
    P5("5.0 Sync status tags from audit ledger")
    P6("6.0 Assemble Appendix P derivations")
    P7("7.0 Sync mirror pages")
    P8("8.0 Polish scan pages")
    P9("9.0 Build PDF snapshots")
    D1[("D1 Book pages HTML")]
    D2[("D2 Status registries")]
    D3[("D3 Figure PNGs")]
    D4[("D4 Precomputed tables")]
    D5[("D5 Scanner state")]
    D6[("D6 PDF snapshots")]
    D7[("D7 Audit and research sources")]
    D8[("D8 R Theory database snapshot (database/)")]
    E7 -->|"source manuscript text (read-only)"| E1
    E5 -->|"read-only ledger state"| E1
    E9 -->|"project board triage state"| E1
    E1 -->|"compute jobs staged via pipeline_client.py"| E11
    E11 -->|"verified compute results (Wolfram / Sage / Python)"| P1
    E1 -->|"audit scripts (verify_bookN.py)"| P1
    P1 -->|"verified expressions"| P2
    P1 -->|"audit chunk ledgers (vol4-audit/)"| D7
    E1 -->|"figure generator scripts (make_graphs.py)"| P2
    P2 -->|"fallback PNGs"| D3
    E1 -->|"injector scripts (sitenav, footer, comments, handoff)"| P3
    D3 -->|"figure files"| P3
    D4 -->|"table values"| P3
    D1 -->|"authored pages"| P3
    P3 -->|"built HTML"| D1
    D1 -->|"pages"| P4
    E4 -->|"embed reference (Desmos)"| P4
    P4 -->|"fixed pages"| D1
    E8 -->|"ledger verdicts (claim statuses)"| P5
    P5 -->|"registry claims (86)"| D2
    P5 -->|"ledger key page and audit tables"| D1
    P5 -->|"linked tag pills"| D1
    D7 -->|"derivation fragments (frag-P-1..P-8)"| P6
    E1 -->|"assemble scripts"| P6
    P6 -->|"appendix-proofs page"| D1
    P6 -->|"claim-to-anchor map (125 entries)"| D2
    D1 -->|"research pages (tables, research, appendix)"| P7
    E1 -->|"manual backup request"| P7
    P7 -->|"synced copies"| E6
    E1 -->|"database snapshot refresh (per-table SQL + reassemble script)"| D8
    D1 -->|"book pages (book0-book24)"| P8
    E10 -->|"daily sweep trigger, one book per run"| P8
    P8 -->|"polish fixes"| D1
    P8 -->|"pointer and log"| D5
    D1 -->|"volume pages"| P9
    P9 -->|"merged PDFs"| D6
    D1 -->|"served site (GitHub Pages)"| E2
    E1 -->|"precomputed table CSVs (committed artifacts)"| D4
    E2 -->|"comment post/get requests per page slug"| E3
    E3 -->|"comment thread data"| E2
```

Process grounding: 1.0 = validation/bookN/verify_bookN.py numbered checks plus vol4-audit/ chunk ledgers (audit_<chunk>.py + LEDGER_<chunk>.md per WORKFLOW.md §6); 2.0 = make_graphs.py / gen_figs_bookN.py (e.g. validation/book6/gen_figs_book6.py, validation/book8/gen_figs_book8.py) per-book fallback renderers (WORKFLOW.md §4); 3.0 = inject_sitenav.py, inject_footer.py, inject_comments.py, inject_handoff.py, build_series_index.py, build_series_toc.py (built pages include the published page groups appendix-q/, works-cited/, contents/, code/, vol5/ alongside book0–book24); 4.0 = test_embeds.py (Desmos latex ↔ fallback PNG ↔ caption consistency) + verify_anchors.py; 5.0 = sync_status.py refresh/render/link/sync-claims/check pipeline (full source observed); 6.0 = research/_build_p/assemble.py + build_derivations_registry.py; 7.0 = manual backup observed via the mirror's commit be47ccb4 ("Backup 2026-09-25: updated webpages (tables/research/appendix) from r-theory-rewrite@c0faab2") — no sync script exists in this tree; 8.0 = scanner/README.md police scanner (rewrite-polish-scanner cron) with scanner/pointer.json + scanner/scan.log — scope book0→book24 per the site-dist scanner/README.md (range extended from book0–book19 by Kit's 2026-12-15 ruling; site-dist scanner/pointer.json = {"next": 23} at rebuild time; the main-branch pointer differs and branch authority for the cron remains unverified per scanner/README.md's provenance note); 9.0 = pdf/build.py.

## 3. Entity–relationship diagram

No runtime data model observed — this is a static site repo. The ERD below models the document structure actually seen in the files.

```mermaid
erDiagram
    BOOK {
        string dirname PK
        int book_number
        string volume
        string title
    }
    SECTION {
        string anchor_id PK
        string book_dirname FK
        string heading
    }
    FIGURE {
        string embed_id PK
        string book_dirname FK
        string latex
        string fallback_png
        string caption
    }
    STATUS_CODE {
        string code PK
        string label
        string meaning
    }
    CLAIM {
        string claim_id PK
        string book_dirname FK
        string ledger_status
        string site_code FK
        string basis
    }
    DERIVATION {
        string anchor PK
        string claim_id FK
        string appendix_page
    }
    TABLE {
        string name PK
        string csv_path
        string format
    }
    TABLE_CITATION {
        string book_dirname FK
        string table_name FK
        string section_anchor
    }
    RESEARCH_NOTE {
        string filename PK
        string topic
    }
    DATABASE_SNAPSHOT {
        string snapshot_date PK
        int theorem_rows
        int dependency_edges
        int terms
    }
    THEOREM_ROW {
        string theorem_id PK
        string snapshot_date FK
        string status
    }
    TERM {
        string term PK
        string snapshot_date FK
    }
    PAGE_GROUP {
        string dirname PK
        string title
    }
    CALIBRATION_PREDICTION {
        string pred_id PK
        string title
        string status
    }
    BOOK ||--o{ SECTION : contains
    BOOK ||--o{ FIGURE : shows
    CLAIM }o--|| BOOK : belongs_to
    CLAIM }o--|| STATUS_CODE : carries
    CLAIM ||--o| DERIVATION : documents
    BOOK ||--o{ TABLE_CITATION : cites
    TABLE ||--o{ TABLE_CITATION : cited_in
    RESEARCH_NOTE ||--o{ CALIBRATION_PREDICTION : lists
    DATABASE_SNAPSHOT ||--o{ THEOREM_ROW : holds
    DATABASE_SNAPSHOT ||--o{ TERM : defines
    THEOREM_ROW }o--o{ THEOREM_ROW : depends_on
    BOOK ||--o{ PAGE_GROUP : published_with
```

The three claim registers are distinct and NOT interchangeable (research/STATE_OF_R_THEORY_2026-11-05.md): the database snapshot in database/ (1,141 theorem rows, 199 dependency edges, 283 terms, refreshed 2026-11-04), the status registry (195 claims, status_registry.json), and the local theorem_ledger.md register (86 claims, feeding CLAIM above). No complete crosswalk among the three has been established. Published page groups beyond the books — appendix-q/, works-cited/, contents/, code/, vol5/ — are modelled as PAGE_GROUP.

Status codes observed in the sync_status.py canonical key: CP (checked proof), SC (completed symbolic check), NC (completed numerical check), ST (standard imported theorem), MA (manuscript assertion), AX (assumption or axiom), IN (incomplete or failed computation), IC (incorrect result). Claim IDs follow the b<book>-<slug>-<nnn> form (e.g. b6-modules-25-numpy-scipy-001). Figure triplet (Desmos latex, fallback PNG, caption) observed in validation/README.md embed-consistency tests. Comments are forum-backed via the injected block and live in the external Lampy forum, not in this repo.

## Grounding notes
- OBSERVED: README.md full text decoded from the API — series structure (Books 0–24, Volumes 0–V; corrected 2026-12-18, see revision note below), live site URL https://kitcosby.github.io/r-theory-rewrite/, Desmos dependency with PNG fallbacks, tables (E8 30380 weight table, R1/R2/R3a/R3b, matrix archive), validation, guide, manuscript snapshots, series index (575 entries), public domain license (Unlicense).
- OBSERVED: recursive tree listing of 393 paths — book0 through book22 directories (book20/21/22 hold one index.html each, no user-facing book numbers), contents, index, tables, research, appendix, appendix-proofs, validation (book0–book19 + vol4 + README.md), scanner, pdf, vol4-audit, guide, e8, manuscript, title, vol0, vol4, sitemap, plus build scripts (sync_status.py, inject_comments.py, inject_footer.py, inject_handoff.py, inject_sitenav.py, build_series_index.py, build_series_toc.py, verify_anchors.py).
- OBSERVED: WORKFLOW.md — read-only manuscript (Google Docs) and Drive control docs (Master Ledger V4: CP-01…CP-13, CL-001…CL-013, OI-01…OI-29, IC-1…IC-18; Notion project board as triage surface), compute stack (NumPy, SymPy, Wolfram Engine 15.0, exact integer arithmetic), precomputed tables at ~/workspace/tables/ consumed via symlinks, git+SSH push discipline with remote verification, per-book cleanup cycle, and the daily rewrite-polish-scanner cron (scanner/scan.log, scanner/pointer.json).
- OBSERVED: sync_status.py full source — syncs ~/workspace/wolfram/theorem_ledger.md (external to the repo) into status_registry.json (86 claims, Books 2–6), renders ledger/index.html (canonical status key), injects per-book AUDITSTATUS audit tables, wraps tag pills in ledger-key links, and syncs data-claim spans; strict byte-level idempotence (commit fccec4ec, 2026-09-28T22:55Z). Ledger page text states the prose audit ledger is the human record and the manuscript Google Doc stays read-only.
- OBSERVED: status_registry.json meta — 86 claims (b2=46, b3=27, b4=3, b5=2, b6=8), source ~/workspace/wolfram/theorem_ledger.md, generated 2026-09-28T22:50:47Z; id format b<book>-<slug>-<nnn>.
- OBSERVED: derivations_registry.json — 86 claims + 39 results mapped to appendix-proofs anchors (P-1…P-8); research/_build_p/ (assemble.py, build_derivations_registry.py, frag-P-1..P-8.html, claims_b2.json, claims_b3456.json, head.html, toc.html) is the Appendix P build pipeline; appendix-proofs/index.html ("Appendix P — Full Derivations") added 2026-09-28 (commit 757f8af5).
- OBSERVED: inject_comments.py docstring — the comment block calls the Lampy forum at GET/POST /app/api/comments?page=<slug>; one forum thread per page slug is the single source of truth (forum replies mirror onto the site and site comments mirror into the forum); on hosts without /app (e.g. the GitHub Pages copy) it degrades to a muted note. Comment sections added site-wide 2026-09-28 (commit 9670c52e); login-return fix 23a5e18d.
- OBSERVED: validation/README.md — per-book verify_bookN.py numbered assertion checks with scope codes (CP/SC/NC/ST/MA/AX/IN/IC) and honest worst-case error bounds; test_embeds.py checks Desmos latex ↔ fallback PNG ↔ caption consistency per book.
- OBSERVED: tables/ directory — 16 files: E8 30380 (table_30380_full.csv, table_30380_dominant.csv, table_30380_summary.json), gammas_critical.csv, M_so16_critical.csv, singlet_critical.csv, Pi_pm_critical.csv, B_critical.csv, U_Splus_critical.csv, Me_reference_diag.csv + Me_reference_params.json, P54_135_diag.csv, Pi0/Pi2/Pi_rest grade-diag CSVs, index.html.
- OBSERVED: research/ — index.html, calibration.html ("R Theory — Calibration Predictions", CAL-P1…P6; CAL-P6 CONFIRMED by proof per commit 9a0ff3dc; ledger opened and extended 2026-09-28), book23_feasibility.md (investigation only at observation time — SUPERSEDED 2026-12-18: book23/ now exists as Book 23, Chirality Anchors, and book24/ as Book 24, The IO-Word Campaign), _build_p/ pipeline sources.
- OBSERVED: pdf/ (build.py + volume-0 book20/21/22, overview, and complete PDFs), manuscript/ (R-Theory-Volume-I/II/III-original.txt snapshots + README), scanner/ (README, pointer.json, scan.log), sitemap/ + sitemap.xml, guide/ (index.html + BUILD_REPORT.md + VERIFY_REPORT.md), title/, vol0/, vol4/ indexes.
- OBSERVED: 18 commits on 2026-09-28 — comment sections + forum links, sitemap, book-navigation panels, calibration ledger (CAL-P1…P6), research index link, sync_status.py idempotence, Appendix P derivations, and the SAD architecture doc itself (34380ae8). Repo pushed 2026-09-28T22:56:00Z.
- OBSERVED: the sync to the R-Theory mirror is manual — R-Theory commit be47ccb4 (2026-09-25, Kit Cosby): "Backup 2026-09-25: updated webpages (tables/research/appendix) from r-theory-rewrite@c0faab2". No sync script, webhook, or cron exists in this repo's tree.
- OBSERVED: repo metadata via API — description "Public-domain, intuition-first visual rewrite of R Theory (E8): Volumes 0–IV, Books 0–22, … Published via GitHub Pages.", has_pages=true, default branch main. (The API description text is itself stale against the current README scope — Books 0–24, Volumes 0–V — noted 2026-12-18; the description was not changed by this diagram rebuild.)
- REVISION 2026-12-18 (diagram rebuild, Wave 2 — sources re-read in the local checkout at origin/main a44abb1 and origin/site-dist ed84849): (1) series scope corrected to Books 0–24 / Volumes 0–V per README.md, with book23/ (Chirality Anchors) and book24/ (The IO-Word Campaign) present in the tree; (2) live-site URL corrected to https://kitcosby.github.io/r-theory-rewrite/ everywhere in this doc (the cosbykit-afk account is locked out, FINAL 2026-11-06); (3) Notion added as external actor E9 — WORKFLOW.md names the Notion project board ("R Theory — Project Board") as triage surface and Notion is the PM system of record; (4) the R Theory database snapshot (database/, per-table SQL + reassemble.sh + this SAD copy) drawn distinctly as D8 / DB with 1,141 theorem rows, 199 dependency edges, 283 terms per database/README.md and research/STATE_OF_R_THEORY_2026-11-05.md — distinct from the 195-entry status registry and the 86-claim theorem_ledger.md register, which are not interchangeable; (5) published page groups appendix-q/, works-cited/, contents/, code/, vol5/ added inside the boundary (all present in git ls-tree origin/main); (6) daily scanner cron added as actor E10 and DFD 8.0 scope fixed to book0→book24 (site-dist scanner/README.md, Kit's 2026-12-15 ruling; site-dist scanner/pointer.json = {"next": 23}); (7) laptop math pipeline added as actor E11 — all math compute legs stage through pipeline_client.py (Wolfram / Sage / Python kinds); the IO-word sweep behind Book 24 runs through run 2317 PROVED.
- INFERRED: the GitHub Pages deployment mechanism (no .github/workflows and no CNAME in the tree; only has_pages=true and the URL in the README text were observed).
- INFERRED: the exact book↔table citation mapping (tables referenced from pages is observed; no machine-mapped per-book citation exists) — the TABLE_CITATION junction models the M:N shape honestly.
- INFERRED: how live Desmos widgets reach readers (embed code in the pages is observed; WORKFLOW.md §4 states live Desmos rendering cannot be browser-verified from the build machine).
