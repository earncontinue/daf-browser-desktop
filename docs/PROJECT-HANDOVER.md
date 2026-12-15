# DAF Browser — Project Handover

**Purpose of this file:** if this project is ever continued on another Muse account,
upload this file (together with `PRODUCT-README.md` and `PRIVACY-POLICY.md`)
and the new Muse will know what the project is, how it started, which version it
is at, where everything lives, and how to finish it. Keep this file updated after
every release.

**Last updated:** 8 December 2026
**Current version:** 0.2.0 — Phase 1. Phase 0 trial build SUCCEEDED (installer 164 MB, 7 Dec 2026); Phase 1 patches pushed (commit 45527f4); run #17 failed on CRLF patch apply, fix ready, run #18 to be dispatched.
**Repository:** https://github.com/earncontinue/daf-browser-desktop (public, MPL-2.0). The older `earncontinue/daf-browser` repo (12 Nov 2026) is the separate Android Chromium fork — do not confuse the two.
**Owner:** Hayat (hyperdaf.com). The browser will belong to the future company
HyperDAF (not registered yet as of 30 Nov 2026).

---

## 1. What DAF Browser is

DAF Browser is an open-source Chromium-based web browser for Windows (64-bit).
It is a full Chromium fork — not a wrapper, not an Electron app, not CEF/WebView2 —
because it must support full Chrome Web Store extensions (Manifest V3), tabs,
and native ad/tracker blocking.

- **Outputs:** a Windows `.exe` installer (for hyperdaf.com) and an `.msix`
  package (for the Microsoft Store).
- **Budget:** $0. No paid tools, no paid services, no paid certificates.
- **Language inside the browser:** professional short English only (worldwide use).
- **Licence:** MPL-2.0 (recommended; matches Brave and Firefox; OSI-approved, which
  is required for free signing via SignPath Foundation).

## 2. How to talk to the owner

- The owner speaks **only Roman Urdu**. Reply to him **only in Roman Urdu**,
  in a pure Pakistani Urdu voice. Never use a European/English accent in voice.
- **Only work talk, brief and direct.** No extra talk, no long explanations.
  ("fazool ki baatein mat karo.")
- Give **one direct next step with its reason** — not a list of options — unless
  he asks for options.
- He types with difficulty and prefers voice. Keep answers short.
- He does **no work himself** in this project. Muse does everything: research,
  code, builds, verification, improvement. He only states changes he wants.
- Deliverable to him: **direct installer download links** — nothing else to do.
- Progress updates include the time. Before any deploy, give working download
  links for both the active zip/installer and the new one.
- A settled "no" from him stays settled — never re-raise it as pending.

## 3. History and decisions (do not reverse these without his word)

| Date | Decision |
|---|---|
| 25 Nov 2026 | Project started. DAF Browser = PC internet browser, extension-supported, `.exe`, listed on hyperdaf.com. A to Z research done (Chromium fork is the only route with full extension support). |
| 25 Nov 2026 | Owner cannot pay anything for this project. $0 budget is a hard rule. |
| 25 Nov 2026 | Distribution: Microsoft Store (MSIX) first, then SignPath free signing. Earning later via HyperDAF marketplace, donations, affiliates — never at launch. |
| 25 Nov 2026 | Browser template **APPROVED** by the owner (see §6). Design research done: no browser uses DAF's exact combination; copyright/trademark risk LOW for layout, MEDIUM for the name "DAF" (DAF Trucks). Recommended: consider "HyperDAF Browser". Name still undecided. |
| 25 Nov 2026 | Project **paused** — owner had no money to register the company. |
| 30 Nov 2026 | **Resumed.** "HyperDAF company hogi." Build now; Store listing only after the company is registered. HyperDAF name is **not registered yet**. |
| 30 Nov 2026 | **Full ownership to Muse.** Muse researches, decides features/settings, builds, self-checks and improves after every build. Project must not leak — **changed same day:** see open-source decision below. |
| 30 Nov 2026 | **Open source.** DAF Browser will be built open source. Why: trust (public code can be audited) and it re-opens free `.exe` signing via SignPath (open source is mandatory for it). |
| 30 Nov 2026 | **Build on GitHub** (no load on Muse's VM). **Coding not started yet** — owner said so; plan first. |
| 30 Nov 2026 | **Hostinger shared hosting CANNOT build it.** Verified: Unlimited plan = 2 CPU, 3 GB RAM, 50 GB disk, 600,000 inodes; "unlimited" covers websites/mailboxes only; no root; Linux server; heavy loads can get the site suspended. Hostinger is only for the download page + installer file hosting. |
| 30 Nov 2026 | **Strongest $0 build method found (deep research):** staged GitHub Actions build on pinned `windows-2022` (see §7). No $0 method is fully issue-free. |
| 30 Nov 2026 | **Corrections to earlier wrong claims:** (1) Hibbiki/chromium-win64 does **NOT** build on GitHub Actions — it builds on the maintainer's own Windows 10 VM. (2) Oracle Always Free was halved on 15 Jun 2026 — safe allowance is now **2 OCPU / 12 GB**, 4/24 only on PAYG (card). (3) Cirrus CI shut down 1 Jun 2026. |

## 4. Current status (8 Dec 2026)

- **Version 0.1.0, Phase 0.** No browser code exists yet. Public GitHub repo
  **created 1 Dec 2026:** https://github.com/earncontinue/daf-browser-desktop
  (public, empty at creation). GitHub **connected** — account `earncontinue`,
  Muse GitHub App installed 1 Dec 2026 with **All repositories** access.
- **Done:** template approved; APK study of DAF Browser Android v2.25; design
  uniqueness research; free-signing + earning research; $0 build-method research;
  this documentation; settings research (`repo/docs/SETTINGS-RESEARCH.md`, 140
  settings, Chrome 159 / Brave 1.100.58 / Firefox 161); staged build workflow
  (`.github/workflows/staged-build.yml`, pinned windows-2022, 16 stages max)
  + `WORKFLOW-NOTES.md` + MPL-2.0 `LICENSE` — all prepared locally and pushed.
- **Skeleton pushed 1 Dec 2026, 19:59 PKT:** all 9 files on `main` (10 commits
  including the empty initial README commit `d5f4a31`); latest commit `9c47aed`
  (WORKFLOW-NOTES.md). Files: README.md, .gitignore, LICENSE (MPL-2.0),
  docs/PROJECT-HANDOVER.md, docs/PRODUCT-README.md, docs/PRIVACY-POLICY.md,
  docs/SETTINGS-RESEARCH.md, .github/workflows/staged-build.yml,
  .github/workflows/WORKFLOW-NOTES.md. Verified via MCP reads: README content
  matches local; staged-build.yml byte-exact (304 lines, 13,515 bytes).
  Upload went through the GitHub web UI (device browser) because the MCP
  `push_files` call returned 403 twice earlier that evening; the Meta Muse AI
  App now shows "Read and write access to code, issues, and pull requests"
  (installation 187893940, All repositories), so MCP writes may work again —
  retry once before falling back to the web UI.
- **Trial build stage 1 STARTED 1 Dec 2026, 20:02 PKT:** run
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/46674254172
  (run #1, Chromium 147.0.7727.101, fresh start, commit 45b8e5a).
  **Run #1 FAILED 20:05 PKT (2m 47s)** at "Fetch Chromium source":
  `fetch chromium --no-history` rejected ("Got bad arguments
  ['--no-history']") — fetch.py parses options only BEFORE the config name
  (verified in fetch.py `handle_args` source). Fixed the same evening:
  `fetch --no-history chromium`, plus the tag line dropped the invalid
  `git fetch --no-history` (`git fetch` has no such flag). D: had 147 GiB
  free and 16,379 MB RAM — disk/RAM were not the problem.
- **Run #2 FAILED 1 Dec 2026, ~21:44 PKT (15m 18s):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/46685975179
  (commit 0f803d4). Fetch step ran 10m 41s, then its `vs_toolchain` hook
  failed: `401 Anonymous caller does not have storage.objects.list access
  to the chrome-wintoolchain GCS bucket` — Google's toolchain download
  denies anonymous access, so no toolchain could be fetched (exit code 2).
  Fixed 2 Dec 2026: job-level `DEPOT_TOOLS_WIN_TOOLCHAIN: "0"` — use the
  runner's preinstalled Visual Studio 2022, as Chromium's own
  windows_build_instructions.md prescribes. Re-dispatched as run #3 (see
  memory note 2 Dec 2026). No MCP workflow-run read tool exists — check
  status via the GitHub Actions web page.
- **Run #3 FAILED 2 Dec 2026, ~16:41 PKT (5h 34m 2s):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/46822167594
  (commit 49b2956). Compile ran its full 4h 30m time box and timed out as
  designed (BUILD_EXIT 124), but "Zip build tree for the next stage" failed
  (17m 23s, exit 1): 7-Zip read 1,193,079 files into a 31 GiB archive, then
  exited 1 on 20 unreadable files — broken symlinks, mostly
  `\third_party\chromium-bidi\node_modules\.bin` (eslint, prettier, tsc, …).
  7-Zip exits 1 on warnings even when the archive is complete, so no
  artifact was uploaded and stage 2 never dispatched. (The run summary's
  "tree uploaded, next stage dispatched" line was stale — it is now gated
  on the zip actually succeeding.) Fixed 2 Dec 2026, 19:06 PKT: the zip
  step records ZIP_EXIT and treats 0 and 1 as success when the archive
  exists (fails only on >= 2 or a missing archive). Re-dispatched as run
  #4. Note: the real tree is 31 GiB, not ~15 GB — the artifact-storage
  question is still open until an upload succeeds.
- **Run #4 FAILED 3 Dec 2026 (03:58 PKT check):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/46906722473
  (commit ba64162). Compile timed out as designed (4h 30m, exit 124), but
  "Zip build tree for the next stage" failed AGAIN (12m 50s, exit 1): the
  zip was created (33.4 GB, 1,195,421 files) and the script printed
  "archive is complete, continuing", yet the step still exited 1 — GitHub's
  pwsh handler fails the step when $LASTEXITCODE is non-zero at script end,
  and echo does not reset it. No artifact uploaded, stage 2 not dispatched
  (the run summary's "uploaded, dispatched" line was wrong again). Fixed
  3 Dec 2026, 06:34 PKT: the zip step now ends with an explicit `exit 0`.
  Re-dispatched as run #5.
  - **Run #5 FAILED at dispatch, 3 Dec 2026, 12:27 PKT (5h 25m 36s):**  https://github.com/earncontinue/daf-browser-desktop/actions/runs/47016431809 (commit abbb94a). Compile timed out as designed (4h 30m, exit 124) and the zip fix WORKED — `build-artifact` uploaded (30.9 GB), so the artifact-storage question is ANSWERED: public-repo uploads of this size work. But "Dispatch next stage" failed (exit 1): `gh workflow run` needs a git repo to discover the repository, and the DAF checkout uses `path: daf-repo`, so the default working directory is NOT a git repo ("fatal: not a git repository"). Stage 2 was never dispatched. Fixed 3 Dec 2026, 13:02 PKT: dispatch now passes `-R "${{ github.repository }}"`. Recovery: run #6 dispatched as stage 2 with resume_run_id = run #5 (47016431809) — stage 1 is NOT restarted, the artifact is there.
- **Run #6 (stage 2) FAILED 3 Dec 2026, ~14:23 PKT (42m 49s):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/47068713307
    (commit cfdb6d0). Failing step "Generate build files (gn gen)":
    "python3_bin_reldir.txt not found. need to initialize depot_tools by
    running gclient or update_depot_tools" — gn never ran. Cause: the
    fresh-start fetch step initializes depot_tools via gclient sync, but
    resume stages skip fetch, so the fresh depot_tools clone was never
    initialized. Compile, zip, upload and stage 3 dispatch all skipped; no
    artifact, no stage 3. Fixed 3 Dec 2026, 16:01 PKT: "Install depot_tools"
    now runs update_depot_tools.bat on every stage. Recovery: run #7 as
    stage 2 again, resuming from run #5's artifact (47016431809) — run #6
    uploaded nothing, so the resume point is still run #5.
- **Run #7 (stage 2) SUCCEEDED 3 Dec 2026, ~22:12 PKT (5h 15m):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/47100895596
  (commit fd99dbe). ALL 19 steps passed — gn gen worked (depot_tools
  init fix confirmed), compile timed out as designed (124), zip passed,
  build-artifact uploaded (33.5 GB), and **"Dispatch next stage"
  SUCCEEDED — stage 3 auto-dispatched as run #8
  (47159750965, 22:12 PKT)**. This is the FIRST fully green stage AND
  the first verified auto-chain (the `-R` dispatch fix works). No
  installer yet — the build is still incomplete (stage 3+ compiles on).
- **Run #8 (stage 3) FAILED 3 Dec 2026, ~22:43 PKT (31m 5s):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/47159750965
  (commit fd99dbe). Failing step "Compile (time-boxed)" (2m 22s, 65
  steps failed, 36,411 left): "vcruntime.h modified since v8_cc.pch was
  built" — the PCH restored from run #7's artifact was built against
  that runner's older MSVC headers, while this runner's headers are
  newer, so all 65 V8-bindings targets using the PCH failed. Not a code
  error — toolchain drift between runners. gn gen passed (depot_tools
  fix confirmed). No artifact, no stage 4. First fix (4 Dec 2026)
  deleted all `*.pch` under `out/Default` before Compile.
- **Run #9 (stage 3) FAILED 4 Dec 2026, ~10:52 PKT (33m 57s):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/47272862186
  (commit d43880c). Compile ran only 1m 12s; 61 steps failed with
  "unable to read PCH file ...\v8_cc.pch: no such file or directory"
  — ninja did not rebuild the deleted PCH. gn gen passed. No artifact,
  no stage 4. Superseding fix (5 Dec 2026): PCH disabled outright via
  `enable_precompiled_headers=false` in GN_ARGS (as in official
  Chromium builds); the delete-PCH step is removed. Recovery: run #10
  as stage 3 again, resuming from run #7's artifact (47100895596) —
  runs #8 and #9 uploaded nothing, so the resume point is still run
  #7 (artifact expires 7 Dec 2026, ~22:08 PKT).
- **Run #10 (stage 3) SUCCEEDED 5 Dec 2026, ~22:06 PKT (5h 17m):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/47516346218
  (commit a2d00ad). ALL steps passed with the PCH-disable fix — compile
  timed out as designed (124), zip passed, build-artifact uploaded
  (33.6 GB), **stage 4 auto-dispatched as run #11**. PCH fix pushed via
  cloud browser (MCP push-files 403 again): commits 9e5e7f9 (workflow),
  784c8f9 (notes), a2d00ad (handover), all verified exact-match.
- **Runs #11–#13 (stages 4–6) all SUCCEEDED 5–6 Dec 2026** (stage 4
  ~03:25 PKT, stage 5 ~08:52 PKT with build-artifact 33.7 GB expiring
  10 Dec 2026, stage 6 ~14:42 PKT dispatch). Clean timeout chain, no
  installer yet (build incomplete).
- **Runs #14–#15 (stages 7–8) SUCCEEDED 6–7 Dec 2026** (stage 7 planned
  timeout exit 124, 5h 14m; stage 8 success, 5h 41m).
- **Run #16 (stage 9) SUCCEEDED 7 Dec 2026, ~03:49 PKT — INSTALLER
  READY:** https://github.com/earncontinue/daf-browser-desktop/actions/runs/47695681778
  — compile exit 0, installer artifact `daf-browser-installer` 164 MB
  (171,620,492 bytes, sha256 f67ccf34…, artifact ID 16013333810, expires
  6 Jan 2027 ~03:49 PKT) uploaded. Trial build chain COMPLETE — stock
  Chromium 147.0.7727.101, no branding. Owner downloaded it 7 Dec,
  installed 8 Dec: installs as **"Chromium"** (mini_installer.exe from
  the artifact zip, which also contains chrome.exe + chromedriver.exe).
  Owner confirmed via screenshot: plain Chromium new tab. Phase 0 done.
- **Phase 1 STARTED 8 Dec 2026, 13:27 PKT** (owner order, after seeing
  the Chromium screenshot): brand it to the approved template. Name
  confirmed by owner: **DAF Browser**. Template file:
  `~/workspace/user/files/DAF_Browser_Template__1.html` (1,569 lines,
  copy in `~/workspace/daf-browser/reference/`). Patch set
  `daf-patches/` (01-branding 28 KB, 02-icons 464 KB, 03-daf-dashboard
  504 KB, 04-brand-colors 8 KB + README) pushed 8 Dec 14:10 PKT,
  commit **45527f4** ("Add Phase 1 patches: DAF branding, icons,
  dashboard, brand colors"). Dashboard TS verified tsc-clean; all 4
  patches git apply --check passed on exact 147.0.7727.101 files.
  Honesty notes: stat cards show 0 until DAF Guard (Phase 2); Guard
  section display-only "Not fully protected"; some "Chromium" mentions
  (download warnings etc.) remain for a second branding pass.
- **Run #17 (Phase 1 stage 1) FAILED 8 Dec 2026, ~15:00 PKT (49m):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48026809840
  (commit 45527f4). Step "Apply DAF patches" failed in 0s, exit 1:
  `patch failed: chrome/app/chromium_strings.grd:294`. Root cause
  (proven by exact reproduction): NOT a version mismatch — the repo
  had no `.gitattributes`, so Git for Windows (core.autocrlf=true) on
  the runner checked `daf-patches/*.patch` out as CRLF, and a CRLF
  patch cannot apply to LF Chromium files. Fix (local, ready to push):
  new `.gitattributes` (`*.patch text eol=lf`); workflow patch step now
  strips CR (`sed -i 's/\r$//'`) as defence in depth and is idempotent
  (`git apply --check --reverse` skips already-applied patches — also
  fixes a latent bug: resume stages restore an already-patched tree).
  WORKFLOW-NOTES.md item 12 + daf-patches/README.md updated.
- **Run #18 (Phase 1 stage 1) SUCCEEDED 8 Dec 2026, ~21:41 PKT (5h 29m):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48047418011
  (commit 0ba3678). CRLF fix WORKED — "Apply DAF patches" passed in 1s
  (all 4 patches clean), gn gen passed, compile timed out as designed
  (124), build-artifact uploaded (31 GB, sha256 e25ffbdd…). **Stage 2
  auto-dispatched as run #19 (48109144053).**
- **Run #19 (stage 2) SUCCEEDED 9 Dec 2026, ~03:18 PKT:**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48109144053
  — build-artifact 31.1 GB (33,430,752,037 bytes, sha256 a0195eba…,
  artifact ID 16222534434), retention 4 days, **expires ~13 Dec 2026
  ~03:17 PKT**. Stage 3 auto-dispatched as run #20.
- **Run #20 (stage 3) FAILED 9 Dec 2026, ~03:49 PKT (30m 1s):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48175009836
  — NOT a timeout, a real build error: the `lint_css` target failed —
  Chromium stylelint found **649 errors, all in
  `daf_dashboard.css`** (single-line rules, no blank lines between
  rules; rules `declaration-block-semicolon-newline-after`,
  `rule-empty-line-before`, plus `string-quotes: single`,
  `color-hex-length: short`). No C++ error. Build stopped at
  1,218/37,827 steps. No artifact. Fix (10 Dec 2026): CSS reformatted
  to Chromium style (277 → 1,233 lines, formatting only — PostCSS AST
  comparison shows 0 selector/property/value changes), real stylelint
  17.0.0 with Chromium's verbatim config: old file reproduces exactly
  649 errors, new file **0 problems**; patch 03 regenerated (518,409
  bytes, only the CSS section differs — control proof: regenerating
  with old CSS reproduces the old patch byte-for-byte).
- **Run #21 (stage 3 retry) FAILED 10 Dec 2026, ~10:57 PKT (26m 19s):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48480065593
  (commit 06013b6) — step "Apply DAF patches" failed in 1s: 01 + 02
  skipped as already applied, 03 FAILED (`BUILD.gn:22`,
  `new_tab_page.gni:10`, `new_tab_page_ui.cc:767`,
  `build_webui.gni:154` "patch does not apply" + 8 "already exists"
  for new files), 04 never reached. Root cause (proven by exact
  reproduction of the old step logic): the restored tree held the OLD
  patch 03; the run #17 skip-check only recognises an IDENTICAL patch,
  never a CHANGED one. (A monitor report claimed "daf-css.patch /
  browser_view.cc" — WRONG, no such patch/file; job log is the
  evidence.) Fix (10 Dec 2026): workflow patch step is now
  revert-then-apply — per patch: skip if identical, apply if fresh,
  else revert the OLD version from repo history (resume-base commit via
  `gh api` head SHA; checkout now `fetch-depth: 0`) and apply the new
  one; any unexplained state fails loudly and a failed apply restores
  the old version. Proven in simulation on authentic 147.0.7727.101
  baselines: old logic reproduces run #21 line-for-line; new logic on
  the old-patched tree exits 0 with all 32 files byte-identical to
  `work/stage/`; fresh-tree and same-version-resume paths also pass.
- **Run #22 (stage 3 retry #2) SUCCEEDED 10 Dec 2026, ~18:47 PKT:**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48504976769
  (commit 419c49a) — revert-then-apply fix CONFIRMED in production:
  patch step passed, compile timed out as designed (124),
  build-artifact uploaded (31.3 GB, sha256 e1843ef0…). Stage 4
  auto-dispatched as run #23.
- **Run #23 (stage 4) SUCCEEDED 11 Dec 2026, ~00:05 PKT (5h 18m):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48560086502
  — clean timeout (124), build-artifact 31.4 GB (sha256 c336edac…,
  expires ~15 Dec 00:01 PKT). Stage 5 auto-dispatched as run #24.
- **Run #24 (stage 5) CANCELLED 11 Dec 2026, ~05:55 PKT (5h 50m):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48623975688
  — NOT a build error: GitHub cancelled the job at the 350-min cap.
  Restore took 70.6 min + extract 12.1 min, compile ran 262.8 min and
  was killed 8 min short of its 4h 30m box; no zip/upload, 0 artifacts,
  stage 6 not dispatched. Fix: job cap 350 → 360 min (GitHub max) +
  compile box 14400s (4h 00m) for the retry.
- **Run #25 (stage 5 retry) SUCCEEDED 11 Dec 2026, ~11:47 PKT:**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48694146308
  (commit 7f9288a) — cap 360 + 4h compile box fix CONFIRMED: clean
  timeout (124), build-artifact 31.5 GB (expires ~15 Dec 11:43 PKT).
  Stage 6 auto-dispatched as run #26.
- **Run #26 (stage 6) FAILED 11 Dec 2026, ~12:25 PKT (38m 13s):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48731042282
  — compile 14.4 min, then the `lint_ts` target failed: ESLint found
  **5 errors in `daf_dashboard.ts`**, all
  `@typescript-eslint/no-unnecessary-type-assertion`. No C++ error.
  Fix (11 Dec 2026): 5 assertions removed (lines 235, 240, 358, 472,
  1158 — local reproduction with Chromium 147's pinned eslint
  9.20.1/@typescript-eslint 8.46.1/TS 5.9.3 reproduces exactly 5
  errors; the transcribed log's "486" line does not reproduce and
  removing that assertion breaks tsc, so it stays). Real ESLint:
  old file 5 errors, new file **0 problems**; tsc --noEmit clean.
  Patch 03 regenerated (518,319 bytes, only the TS section differs —
  control proof byte-for-byte).
- **Run #27 (stage 6 retry) FAILED 11 Dec 2026, ~13:56 PKT (39m):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48743377866
  (commit 1840e60) — the ~31 GB artifact download arrived truncated:
  7-Zip extract failed "Unexpected end of archive", compile never
  ran. The artifact on GitHub is fine (run #26 extracted the same
  one); transient download truncation. Fix: Extract step checks the
  7z exit code and, on failure, re-downloads the artifact once via
  `gh run download` and extracts again.
- **Run #28 (stage 6 retry #2) SUCCEEDED 11 Dec 2026, ~21:16 PKT:**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48772427050
  (commit c0f8a3e) — clean timeout (124, compile full 4h box),
  build-artifact 34.1 GB (expires ~15 Dec 21:16 PKT). Extract-retry
  fix worked. Stage 7 auto-dispatched as run #29.
- **Run #29 (stage 7) FAILED 11 Dec 2026, ~23:49 PKT (2h 23m):**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/48824997063
  — real C++ error at 1,580/8,634 steps: `daf_color_mixer.cc`,
  19 errors "no viable overloaded '='" — `ui::ColorRecipe` was
  incomplete (`color_mixer.h` only forward-declares it; the
  definition is in `ui/color/color_recipe.h`, which our .cc never
  included). Latent patch bug — the target was first built at
  stage 7. Fix (12 Dec 2026): one include added
  (`#include "ui/color/color_recipe.h"`, stock
  `chrome_color_mixer.cc` pattern); g++ syntax-only vs real
  147.0.7727.101 headers: old file reproduces the failure, new
  file 0 errors. Patch 04 regenerated (6,453 bytes, only the .cc
  section differs — control proof byte-for-byte).
- **Run #30 (stage 7 retry) SUCCEEDED 13 Dec 2026, ~03:08 PKT:**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/49003251982
  (commit 822c145) — clean timeout (124, compile full 4h box),
  build-artifact 34.2 GB (expires ~17 Dec 03:04 PKT). ColorRecipe
  fix confirmed in production. Stage 8 auto-dispatched as run #31.
- **Run #31 (stage 8) SUCCEEDED 13 Dec 2026, ~04:52 PKT — BUILD
  FINISHED, INSTALLER READY:**
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/49032439756
  — compile 82.2 min, exit 0; "Upload finished installer" success.
  Artifact `daf-browser-installer`, 172,003,462 bytes (~164 MB),
  expires 11 Jan 2027 ~04:52 PKT. Download:
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/49032439756/artifacts/16645762803
  (GitHub Actions artifact zip — contains mini_installer.exe;
  sign-in as earncontinue needed to download). No stage 9 —
  the chain is complete. Monitoring cron disabled (stage 7 scope
  ended; run #30 outcome recorded).
- **Direct download link LIVE (14 Dec 2026, 14:25 PKT):** GitHub
  Release v1.0.0-phase1 published with the installer attached —
  `daf-browser-installer.zip`, 172,003,462 bytes (~164 MB), API
  verified. Direct URL:
  https://github.com/earncontinue/daf-browser-desktop/releases/download/v1.0.0-phase1/daf-browser-installer.zip
  (public — no sign-in needed). Release page:
  https://github.com/earncontinue/daf-browser-desktop/releases/tag/v1.0.0-phase1
- **Windows test — BLANK NEW TAB BUG (14 Dec 2026, 15:17 PKT):**
  Hayat installed v1.0.0-phase1: taskbar pin prompt "DAF Browser" +
  D logo OK, frame DAF green tint OK, but every new tab opens blank
  white — no DAF Dashboard. Infobars still say "Chromium" (second
  branding pass, separate item). Root cause (proven from Chromium
  147 sources): `optimize_webui = !is_debug` — the release build
  runs the WebUI optimizer, which bundles only the
  `optimize_webui_in_files` entry points; `daf_dashboard.js` is
  imported by nothing, so it never reached the pak and the module
  script 404d. TrustedTypes CSP verified NOT the cause. Fix:
  `"daf_dashboard.js"` added to `optimize_webui_in_files` in the
  NTP BUILD.gn; patch 03 regenerated (518,934 bytes, only the
  BUILD.gn hunk differs — control proof byte-for-byte,
  `git apply --check` pass, applied tree byte-identical to stage
  for all 12 files). NOT pushed yet — push + dispatch by hand.
- **Fix PUSHED (14 Dec 2026, 15:33 PKT):** 4 commits, HEAD
  `dc9028c` — `65a3d5e` patch 03 fix, `0349375` README,
  `03213a1` WORKFLOW-NOTES item 19, `dc9028c` handover.
  GitHub copy of patch 03 verified: 518,934 bytes, SHA-256
  `9b470060…` matches the regenerated file.
- **Run #32 — ACCIDENTAL TAG RUN (14 Dec 2026, 13:11 PKT):**
  publishing release v1.0.0-phase1 created tag v1.0.0-phase1,
  which triggered the workflow's `push: tags: v*` trigger — a
  fresh stage 1 build on OLD code (822c145, default inputs, no
  resume). No guard for the push event exists in the workflow.
  It blocks run #33 via the `daf-staged-build` concurrency
  group (cancel-in-progress: false). **Cancelled 14 Dec ~15:38
  PKT** (API verified: status completed, conclusion cancelled).
  LESSON: the tag trigger must go (or be guarded) before the
  next release tag, or every release spawns a rogue fresh chain.
- **Run #33 — STAGE 9 FAILED (14 Dec 2026, ~16:09 PKT):**
  compile only ~55s. Error (job log, API-verified):
  `bundle_js.py: AssertionError: 3+ input files not supported`.
  Proven from Chromium 147's `ui/webui/resources/tools/
  bundle_js.py` line 149: the bundler hard-codes max 2 entry
  points (2 outputs + 1 shared chunk) — a 3rd entry can NEVER
  work. So the dc9028c fix (adding daf_dashboard.js to
  optimize_webui_in_files) was the wrong approach. Patch step +
  gn gen passed; no artifact, no stage 10.
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/49266513044
- **Next fix (approved by Hayat 14 Dec ~19:21 PKT):**
  `optimize_webui=false` in the staged-build GN_ARGS — no bundling
  at all, every TS file served individually (the unbundled path the
  README first assumed). One token in staged-build.yml; build gets
  faster (no bundle/minify); only chrome:// pages load unbundled
  files (web pages unaffected). Then stage 9 retry from run #30's
  artifact (still valid to ~17 Dec 03:04 PKT) on the new HEAD.
- **Run #34 — STAGE 9 SUCCEEDED (15 Dec 2026, ~00:47 PKT):**
  conclusion success, HEAD d1f29a1. optimize_webui=false fix
  WORKED — no bundle_js error. Installer artifact
  `daf-browser-installer` ID 16791548419, **171,977,929 bytes
  (~164 MB)**, expires 13 Jan 2027.
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/49309043918/artifacts/16791548419
  Monitoring cron disabled itself (outcome known). Next: publish
  a new installer release (tag as Hayat decides — do NOT reuse
  v1.0.0-phase1 blindly) and re-test the Dashboard on Windows.
  WARNING: publishing a release tag will again trigger the
  `push: tags: v*` rogue fresh chain (run #32 lesson) — remove
  or guard the trigger first (needs Hayat's approval). Then
  Phase 2.
- **Release decision (Hayat, 15 Dec 2026, 10:20 PKT — "jaise
  teek kam hota hai karo"):** NEW tag **v1.0.1-phase1** for the
  fixed installer (proper versioning — never silently replace
  bytes under v1.0.0-phase1). Trigger removed from
  staged-build.yml first (workflow_dispatch only), pushed as
  commit after d1f29a1; WORKFLOW-NOTES item 21 records it.
  Release draft + installer attach follow after the push is
  verified. The v1.0.0-phase1 release stays as-is (buggy
  installer) — do not send new users to it.
- **NEW BUILD CRASH (15 Dec 2026, 10:37 PKT):** user installed
  the run #34 artifact (new build) — every new tab crashes:
  "Aw, Snap! RESULT_CODE_KILLED_BAD_MESSAGE", even on Reload.
  Dashboard TS has no Mojo/chrome.send (verified); HTML loads
  only daf_dashboard.css + daf_dashboard.js. Guest window
  renders its page fine (renderer works), but Guest never loads
  the real NTP so that test was inconclusive.
- **PRODUCT RULE (Hayat, 15 Dec 2026, 10:44 PKT):** Dashboard
  must show in EVERY state — login or not, Guest or new
  profile — every feature/upgrade visible without login.
  Guest NTP override (serve Dashboard in Guest too) is a
  separate fix for the next build. Release v1.0.1-phase1 must
  NOT publish until the crash is fixed.
- **SETTINGS TEST (15 Dec 2026, 12:31 PKT):** chrome://settings
  OPENS FINE, no crash — the crash is NTP-ONLY. WebUI and the
  browser are fine; the cause is in the NTP code path
  (Dashboard HTML/CSS/JS or the C++ data source). Next
  diagnostic: new-profile test (fresh profile has no saved
  data — tells whether the build or the old profile's stored
  data, e.g. localStorage, is the cause).
- **SETTINGS ICONS — USER ORDER (15 Dec 2026, 12:31 PKT):**
  Settings sidebar icons are Chrome's — they must become
  DAF icons. "About Chromium" also shows in the sidebar.
  Second branding pass item — AFTER the crash fix, not now.
- **FULL BRANDING ORDER (Hayat, 15 Dec 2026, 12:38 + 12:41
  PKT):** NO "Chromium" anywhere in the browser (About page,
  infobars, download warnings, extension alerts). NO other
  app/brand/OS name anywhere (incl. "Google" in Settings).
  NO icon other than DAF Browser's branding icon anywhere
  in the browser. **EXPANDED 12:41 PKT:** the whole browser
  looks like Chrome — if Settings submenu and pages look
  like Chrome's, people will call it a Chrome copy, and
  that is WRONG. Redesign ALL of Settings (every submenu)
  and ALL chrome:// pages in DAF Browser's OWN unique style
  (DAF branding: green #69b400/#4e8f00, Manrope+Sora, white
  blocks, light grey bg) so it is unique in the world and
  never looks like a copy. This is a big second-branding-
  pass + full internal-pages redesign — AFTER the crash fix,
  phased (Settings first, then other pages). Installed build
  CONFIRMED by the About screenshot: **147.0.7727.101
  (Developer Build) (64-bit)** — the new run #34 build.
  Copyright line already correct ("Copyright 2026 HyperDAF").
- **NEW-PROFILE RESULT (15 Dec 2026, 12:42 PKT, 2
  screenshots):** new profile ALSO crashes with the SAME
  **Aw, Snap! RESULT_CODE_KILLED_BAD_MESSAGE** (fresh
  profile, no saved data — the profile-setup "Welcome!"
  dialog even shows the crashed tab behind it). **CONFIRMED:
  the bug is IN THE BUILD, not the profile.** Profile-data
  / localStorage theory is dead.
  Extra branding items from the screenshot: toolbar
  "Sign in to Chromium?" button + omnibox "ask AI Mode"
  placeholder — both go on the redesign list.
- **PAK INSPECTION (15 Dec 2026, 12:44–12:57 PKT):** run
  #34 installer downloaded here, sha256 verified, opened:
  Dashboard files ARE in resources.pak and VALID — HTML
  (id 21039), CSS (21040), JS (21065, node --check OK),
  4 woff2 fonts (21035–21038), PNGs (IDAT OK). CSP override
  verified correct against Chromium 147 source. **So the
  build shipped fine — the crash is a runtime issue, and
  the only functional difference from the non-crashing run
  #31 build is optimize_webui=false.**
- **CRASH FIX PLAN (approval pending, 15 Dec 2026,
  12:57 PKT):** (1) remove optimize_webui=false (optimize
  ON again, as in run #31); (2) BUILD.gn
  optimize_webui_in_files = ["new_tab_page.js",
  "daf_dashboard.js"] — lazy_load.js replaced (bundle max
  2 entries, verified in bundle_js.py; lazy_load is stock
  NTP code our page never loads); (3) HTML loads
  daf_dashboard.rollup.js; (4) regenerate patch 03, push,
  stage-9 rebuild run #35 (~3h), new installer, user test.
  Honest note: most likely fix; if it still crashes, next
  step is bisecting the JS.
- **FIX APPROVED + PUSHED (Hayat, 15 Dec 2026, 14:01 PKT
  — "Haan, fix karke rebuild karo"):** patch 03 regenerated
  (519,505 bytes, sha256
  `4a076b9edd415e75542a784285fbb5ace2b629faeba7d27fe80884675358e1d0`;
  `git apply --check` PASS on pristine 147 files; BUILD.gn
  now ["new_tab_page.js", "daf_dashboard.js"], HTML loads
  daf_dashboard.rollup.js); optimize_webui=false removed
  from staged-build.yml; WORKFLOW-NOTES item 22 records the
  crash + fix. **Commit `d7bf81a` on main (15 Dec 2026,
  14:20 PKT, browser task 14:03–14:22 PKT):** ONE commit with
  all 3 code files (+53/−20), parent 3897c97, verified on the
  commit page + API; GitHub web UI makes one commit per file,
  so the task used a temp branch + PR #1 squash-merge (branch
  deleted). No workflow run dispatched. Next: stage-9 run #35
  resuming from run #30's build-artifact (49003251982, expires
  ~17 Dec 03:04 PKT) with compile_timeout_seconds=14400.
  **Run #35 DISPATCHED 15 Dec 2026, 14:25 PKT** (run ID
  49507496102,
  https://github.com/earncontinue/daf-browser-desktop/actions/runs/49507496102,
  API-verified in_progress, head 4d6a2fb). Monitoring cron
  re-enabled (interval 3h, next check 15:47 PKT).
  **Run #35 SUCCEEDED 15 Dec 2026, ~16:28 PKT (API-verified
  18:49 PKT):** stage 9 exit 0, ~2h 03m (14:25–16:28 PKT),
  no bundle_js error (crash fix worked in the build).
  Installer artifact `daf-browser-installer`, ID
  16872202637, 172,087,857 bytes (~164 MB), expires 14 Jan
  2027. Monitoring cron fired 18:47 PKT, recorded the
  outcome and disabled itself. **Next: user tests the new
  installer on Windows — new tab must show the DAF Dashboard
  with no Aw, Snap! crash.**
- **Not done:** Phase 2 features, Store listing, second branding
  pass for remaining "Chromium" mentions.
      
## 5. Where everything lives

- This documentation: `~/workspace/daf-browser/docs/`
  (`PROJECT-HANDOVER.md`, `PRODUCT-README.md`, `PRIVACY-POLICY.md`)
- Research reports: `~/workspace/research_notes/`
  - `daf-browser-a-to-z-research-20261125-1634/report.md` — engine choice, extensions, installer, effort
  - `daf-browser-free-signing-earning-20261125-1649/report.md` — free signing + earning
  - `daf-browser-design-uniqueness-20261125-20261125-1800/report.md` — copyright/trademark research
  - `daf-browser-apk-desktop/` — study of the owner's Android app DAF Browser 2.25 (APK notes, real dashboard HTML, real logo)
  - `daf-browser-free-build-method-20261130-0702/report.md` — strongest $0 build method
- Approved template (web artifact): `daf-browser-template`
- Design research page (web artifact): `daf-browser-design-research`
- Free build method page (web artifact): `daf-browser-free-build-method`
- Real logo (APK): folded-ribbon letter D, green left fold, orange right curve,
  on a white circle — file `~/workspace/research_notes/daf-browser-apk-desktop/apk-logo.png`
  (also `~/workspace/daf-browser-assets/` has a generated logo — do not use it;
  the APK logo is the real one)
- Owner memory: `~/MEMORY.md` (section "DAF Browser")

## 6. Product spec — the approved template (build exactly this)

- **Brand:** folded-ribbon D logo; green `#69b400` / `#4e8f00`, soft green
  `#eef7dd`, teal `#0a7d6e`; fonts Manrope (body) + Sora (headings); light mode
  is the **default** (dark stays a choice).
- **Homepage = DAF Dashboard (default):** header → pill search bar with green Go
  button → live clock + weather strip → 4 stat cards with sparklines (Trackers
  blocked, Ads blocked, Data saved, Time saved) → Shortcuts — Quick Grid
  (full width; default tiles Google, YouTube, Wikipedia, DuckDuckGo, Gmail,
  Facebook, WhatsApp, GitHub; up to 11 tiles + Add tile) → DAF Guard card →
  **DAF Urdu, special design, centered** → Quick Tools + Library in one centered
  row below DAF Urdu. Cards and stats are draggable to rearrange; layout is saved.
  **Removed from dashboard:** Continue Browsing and Downloads cards (their pages
  open via Settings/menu). **No "DAF Browser" text/icon at top-left** — the first
  tab comes directly. Search bar below the address bar: professional, round,
  with a professional Search button.
- **DAF Guard** (renamed from "Privacy Shield" for trademark safety): native
  ad/tracker blocking with blocked count; IP / Location / Time Zone toggles
  (Location default OFF). Do not copy Brave's "Shields" name or lion icon.
- **DAF Urdu:** built-in Urdu tool + **phonetic keyboard, on/off from Settings,
  default ON**. ON shows an on-screen QWERTY phonetic keyboard (a=ا, b=ب, s=س,
  q=ق; Shift for آ, ص, ڈ, ٹ) in the dashboard box and toolbar popup. OFF restores
  the old Roman Urdu → Space conversion method.
- **Bundled extensions (v1.0):** DAF Urdu + Full Page Fetch, pre-bundled.
  Chrome Web Store is the primary install route for other extensions.
- **Screens (from the APK, as desktop views):** Settings, Extensions, History,
  Downloads, Bookmarks, Profile, About (2.25 / com.dafbrowser.app), Debug Log,
  Privacy Policy, Private Window.
- **Settings groups include:** Homepage (DAF Dashboard default), Urdu Phonetic
  Keyboard (ON/OFF), Theme (Light default), History and downloads (Open History /
  Open Downloads buttons).
- **Rules:** professional icons only; only professional short English inside the
  browser; do not copy any brand's design, icons, copy, or name.

## 7. Build plan (the $0 method)

- **Repo:** public GitHub repo (public = free unlimited Actions minutes).
  Do not vendor the Chromium source in the repo.
- **Method:** staged GitHub Actions build, copying the
  `ungoogled-software/ungoogled-chromium-windows` pattern (16 sequential stages)
  — **copy its build pattern only, never its patches** (ungoogled strips Chrome
  Web Store access; DAF needs the opposite: plain Chromium + own branding, like
  Hibbiki, with Google API keys for Sync).
- **Runner: pin `windows-2022` everywhere. Never `windows-latest`** (now Windows
  Server 2025: D: drive removed, only ~33 GB free on C:; windows-2022 has
  C: ~77–93 GB free + D: ~147 GB free; only 14 GB is guaranteed — re-measure
  with `Get-PSDrive` on the first run).
- **Limits:** 4 vCPU / 16 GB RAM per job; 6 hours per job (self-hosted: 5 days);
  cache 10 GB/repo (useless for sccache — do not plan on it); artifact storage
  is ambiguous for public repos (500 MB in the table vs "free for public
  repositories" — verify on the first trial run; delete the previous stage
  artifact, retention 1–4 days).
- **How a stage works:** download previous `build-artifact` (~15 GB),
  run `python build.py --ci -j 2` (only 2 parallel jobs — linking on 16 GB RAM
  is the bottleneck); exit 124 (timeout) → zip `build/src` and upload as the
  next stage's artifact; exit 0 → upload final packages. Expect **15–35 hours
  wall per clean x64 release**, up to 16 stages. Trigger on tag push only,
  never per commit. Do x64 first; x86/ARM only after x64 is green.
- **Source:** `fetch chromium --no-history` or source tarball + pruning list.
  Never a full-history clone.
- **Slim GN args:** `is_debug=false`, `is_component_build=false`,
  `symbol_level=0`, `blink_symbol_level=0`, `v8_symbol_level=0`,
  `chrome_pgo_phase=0`, `proprietary_codecs=true`, `ffmpeg_branding="Chrome"`,
  `target_cpu="x64"`, `target_os="win"`, `dcheck_always_on=false`,
  `enable_nacl=false`. Build only `chrome`, `chromedriver`, `mini_installer`.
- **Packaging:** `mini_installer` target produces `mini_installer.exe` (ship it,
  optionally re-wrapped with Inno Setup for a branded installer UI). MSIX via
  `makeappx.exe` + `AppxManifest.xml` in a short separate job. Ship MSIX
  **unsigned for Store submission** (Partner Center re-signs it free); for
  sideloading, a self-signed variant (users must import the test cert).
  Windows will not install an unsigned MSIX at all.
- **Signing the `.exe`:** SignPath Foundation, free for qualifying open-source
  projects (OSI-approved licence, public repo, released + maintained).
- **Installer size (estimate):** `.exe` ~120–170 MB, MSIX ~100–200 MB.
  Exact size only after the first build.
- **System target:** Windows 11/10 64-bit; 4 GB RAM minimum / 8 GB recommended;
  ~500 MB disk.
- **Backups:** #2 ship-now = rebrand official Chromium snapshots (<1 day, keeps
  full Web Store MV3 support, but is not a fork — say so plainly). #3 experiment
  = Oracle Ampere A1 as a self-hosted runner cross-compiling Windows x64 from
  ARM Linux (documented in principle, no public project found doing it; safe
  free allowance 2 OCPU/12 GB; test once, adopt only if it works).
- **Dead ends — do not use:** building natively on the 8 GB laptop/VM (link OOM);
  Hostinger shared hosting; GitLab Free (400 min/mo); AppVeyor (60 min/job);
  Azure hosted (2 vCPU/7 GB); SourceHut (paid, no Windows); Codeberg (Linux only);
  1 GB free VMs; CEF/WebView2/Electron (no full Web Store extension support).

## 8. How to finish it (phases)

1. **Phase 0 — Feasibility:** public repo + staged workflow + first trial build
   of stock Chromium (no branding yet). Prove the pipeline works.
2. **Phase 1 — Branding + homepage:** name (decide: DAF Browser vs HyperDAF
   Browser, after trademark check), APK logo, green/teal theme, approved
   DAF Dashboard as new-tab page, DAF Urdu + Full Page Fetch bundled.
3. **Phase 2 — Features:** DAF Guard native blocking, privacy settings, tabs,
   phonetic keyboard, Settings screens. Each build self-verified (see §9).
4. **Phase 3 — Packaging:** `.exe` (Inno Setup) + MSIX, auto-update via GitHub
   Releases, SignPath signing. Deliver installer download links to the owner.
5. **Phase 4 — Release:** Windows testing; Store listing **only after HyperDAF
   is registered as a company** and a Company developer account exists;
   trademark clearance/filing for the chosen name before listing.

## 9. Self-improvement loop — mandatory after EVERY release

After every build/release, Muse must do all of this before the next build:

1. **Verify on the real thing.** Check the real built installer/browser on a
   real Windows run — never trust the build log alone. Record what worked and
   what broke, with version numbers and time.
2. **Fix the root cause, not the symptom.** Trace each failure to its own file
   and fix the code there permanently. No jugaad, no bypass, no override, no
   patch files, no duplicate files.
3. **Update this file and the product docs** with the new version, new status,
   new numbers (build time, installer size, issues found/fixed).
4. **Compare with Chrome, Brave and Firefox.** Read their latest release notes
   and feature lists. List what they have that DAF does not.
5. **Research the missing features** (how each feature works, what it needs)
   and add the ones that fit DAF — natively, in DAF's own code and design.
   Never copy their code, icons, copy, or branding.
6. **Measure speed** (see §11) and record the numbers. If a release got slower,
   find why and fix it before shipping.
7. **Changelog + version bump** for every release. Test first, then deploy;
   give the owner active + new installer links before any deploy.

## 10. Browser improvement loop — how DAF catches up with the big browsers

- After each release, research what Chrome, Brave and Firefox shipped recently:
  their release notes, blogs, and feature pages. Pick features that fit DAF's
  promise (privacy, speed, Urdu support, clean dashboard).
- For each candidate feature: research how it works, decide the DAF way to build
  it (native C++ where it belongs, extension where an extension belongs — never
  theme code in a plugin or plugin code in a theme, and here: never fake a
  feature with a shortcut that breaks later).
- Implement, test on a real Windows run, measure speed impact, ship in the next
  version. Keep a "Features researched / added / rejected" list in the changelog.
- Priority order: (1) privacy + security, (2) speed, (3) daily-use features
  (tabs, downloads, passwords, sync), (4) nice-to-have.

## 11. Performance rules — fast, never slow

- DAF Browser must be **fast**: fast startup, fast pages, low memory. Never a
  slow, heavy browser. This is a standing owner order.
- Keep the build slim (slim GN args in §7). Keep the dashboard light (lazy-load
  below the fold; no heavy work at startup). DAF Guard must be native blocking —
  never a heavy extension doing the blocking.
- No feature ships if it measurably slows startup or page load. Measure every
  release: cold startup time, memory at 10 tabs, Speedometer/JetStream score —
  and compare against Chrome and Brave on the same machine. Record the numbers
  in the changelog.
- Note: `chrome_pgo_phase=0` (no PGO) makes the first releases slightly slower
  than official Chrome. When the pipeline is stable, evaluate turning PGO on.

## 12. Store requirements (for listing day)

Microsoft Store needs: a registered company + Company developer account (free),
privacy policy URL (use `PRIVACY-POLICY.md`, hosted on hyperdaf.com), app
description, screenshots, logo, age rating. Browsers are allowed if Chromium is
within 2 major versions of current. Chrome Web Store (for extensions) needs its
own listing + privacy policy. Keep all store documents in this `docs/` folder.

## 13. Open decisions (ask the owner, one at a time)

- Browser product name: **decided 8 Dec 2026 — "DAF Browser"** (owner
  confirmed; MEDIUM trademark risk stands, clearance/filing still due
  before listing).
- Licence: MPL-2.0 recommended (see §1). Confirm with the owner.
- Google API keys for Sync (needed for sign-in/sync to work; without them the
  Web Store still works, Sync does not). Owner's Google Cloud decision needed
  later — not for the first build.
- Second-domain install check: owner will name the domain later.
