# Staged build workflow — notes

Workflow file: `staged-build.yml` (Windows x64 only — no Android, no Linux).
Pattern copied from ungoogled-chromium-windows (16-stage chain); its
patches are NOT copied. Phase 0 trial builds **stock Chromium** to prove
the pipeline; DAF branding patches land in Phase 1.

## How the stages flow

```
Stage 1 (fresh)                          Stages 2-16 (resume)
─────────────────                        ─────────────────────
1. Print disk/RAM (Get-PSDrive C, D)     1. Print disk/RAM
2. Check out this repo (small)           2. Check out this repo
3. Python 3.12 + depot_tools             3. Python 3.12 + depot_tools
4. Windows SDK 10.0.28000.0              4. Windows SDK 10.0.28000.0
5. fetch chromium --no-history            5. Download build-artifact from
   + pin to CHROMIUM_VERSION tag             the previous run, extract to
6. Apply daf-patches/*.patch (none yet)      D:\daf-browser\build
7. gn gen (slim args)                    6-7. Same patch + gn gen steps
8. autoninja -j 2, time-boxed            8. autoninja -j 2, time-boxed
   (chrome + chromedriver                    (continues where stage N
    + mini_installer)                     stopped)
```

Each stage job is capped at 350 minutes (under GitHub's 6-hour hosted
job limit). The compile itself is time-boxed by `compile_timeout_seconds`
(default 16200 = 4.5 h) so fetch/gn/zip/upload still fit inside the job.

## What happens on each exit code

| Compile exit | Meaning | What the workflow does |
|---|---|---|
| `0` | Build finished | Uploads `daf-browser-installer` artifact (`mini_installer.exe`, `chrome.exe`, `chromedriver.exe`, 30-day retention). Chain stops. |
| `124` | Time budget used up | Deletes the previous `build-artifact`, zips `build/src` (~15 GB), uploads it as the new `build-artifact` (4-day retention), and dispatches stage N+1 automatically, resuming from this run. |
| anything else | Real build error | Fails the run loudly. Do NOT just re-run — read the Compile step log and fix the cause. |

## How to run it

- **Start a fresh build:** Actions → "DAF Browser — staged Windows build"
  → Run workflow → stage `1`, leave `resume_run_id` empty.
- **Resume manually after a timeout** (if auto-chaining ever fails):
  Run workflow → stage = last stage + 1, `resume_run_id` = the run ID of
  the stage that timed out (shown on the run page URL).
- **Release build:** push a tag `v*` (e.g. `v0.1.0`) — it starts stage 1
  fresh. Never trigger per commit.
- **Never run two chains at once** — the `concurrency` group blocks it,
  because both would fight over the single `build-artifact`.

Expected wall time for a clean x64 release: **15–35 hours** across up to
16 stages (ungoogled's measured times for its own patch set).

## First trial run — checklist

Check these on the first run and record the answers in the changelog:

1. **D: free space.** The first step prints `Get-PSDrive C, D`. Confirm
   D: has ~100 GB+ free. Only 14 GB is guaranteed; GitHub is reformatting
   D: with ReFS, so re-measure on every first run of a new image.
2. **Artifact storage question (unresolved).** GitHub's plan table lists
   500 MB free artifact storage, but its billing text says public-repo
   usage is free — and ungoogled demonstrably uploads ~15 GB stage
   artifacts. Watch whether the `build-artifact` upload succeeds. If it
   fails with a quota error, the staged method is dead in this form and
   the Oracle A1 self-hosted runner (research report §4.1) becomes the
   primary method.
3. **SDK install.** The SDK step downloads winsdksetup.exe from
   Microsoft's server (~1 GB) and installs DesktopCPP + debuggers. Note
   how long it takes; if the URL 404s, replace it with the current SDK
   installer link from Microsoft Learn.
4. **Tag pinning.** Run #1 (1 Dec 2026, 20:02 PKT) FAILED at `fetch chromium
   --no-history` — fetch.py only parses options placed BEFORE the config 
   name, so the trailing flag was rejected ("Got bad arguments
   ['--no-history']"). Fixed the same evening: `fetch --no-history chromium`,
   and the tag fetch line dropped the invalid `git fetch --no-history`
   (`git fetch` has no such flag) → `git fetch --depth 1 origin tag
   "$CHROMIUM_VERSION"`. Re-dispatched as run #2. If the tag step fails
   again, check that the version string matches a real Chromium tag.
5. **Windows toolchain download (401).** Run #2 (1 Dec 2026, 21:00 PKT)
   FAILED at `fetch --no-history chromium` after 10m 41s — not the fetch
   flag, but its `vs_toolchain` hook: `401 Anonymous caller does not have
   storage.objects.list access to the chrome-wintoolchain GCS bucket`, so no
   downloadable toolchain. Fixed 2 Dec 2026: job-level
   `DEPOT_TOOLS_WIN_TOOLCHAIN: "0"` — use the runner's preinstalled
   Visual Studio 2022, as Chromium's windows_build_instructions.md
   prescribes. If the next run still cannot find VS, set `vs2022_install`
   to the runner's VS path. (Authenticating to GCS with a service-account
   key is NOT the fix — it would need a Google Cloud account and a secret.)
6. **Stage-artifact zip (7-Zip warnings).** Run #3 (2 Dec 2026, 11:07 PKT)
   compiled 4h 30m then timed out as designed (BUILD_EXIT 124), but FAILED
   at "Zip build tree for the next stage" (17m 23s, exit 1): 7-Zip read
   1,193,079 files into a 31 GiB archive, then exited 1 because 20 files
   could not be opened — broken symlinks / extensionless entries, mostly
   `src\third_party\chromium-bidi\node_modules\.bin` (acorn, eslint,
   prettier, tsc, …) plus a few catapult/dawn/nearby paths. 7-Zip exits 1
   on warnings even when the archive is complete, so the step now records
   ZIP_EXIT and treats 0 and 1 as success when the archive exists (fails
   only on >= 2 or a missing archive); the run summary also branches on
   ZIP_EXIT instead of claiming an upload that never happened. Note the
   real size: 31 GiB, not the ~15 GB estimate — the artifact-storage
   question (item 2) is still unanswered until an upload succeeds. Watch
   item: the run also showed a "windows-2022 environment is deprecated"
   warning (not the failure) — re-validate the runner image per release.
   Run #4 (2 Dec 2026, 19:47 PKT) failed at the SAME step (12m 50s, exit
   1): the zip was created (33.4 GB, 1,195,421 files) and the script even
   printed "archive is complete, continuing", but the step still exited 1
   — GitHub's pwsh handler fails the step when $LASTEXITCODE is non-zero
   at script end, and echo does not reset it. Fixed 3 Dec 2026: the step
   now ends with an explicit `exit 0`.

   7. **Dispatch step needs -R (not a git repository).** Run #5 (3 Dec 2026, 07:02 PKT) compiled 4h 30m and timed out as designed, and the zip fix WORKED — `build-artifact` uploaded (30.9 GB), so the artifact-storage question (item 2) is ANSWERED: public-repo uploads of this size work. But "Dispatch next stage" failed (exit 1): `gh workflow run` needs a git repo to discover the repository, and the DAF checkout uses `path: daf-repo`, so the default working directory is NOT a git repo ("fatal: not a git repository"). Stage 2 was never dispatched; run #5 left a good artifact with nothing to resume it. Fixed 3 Dec 2026: the dispatch command now passes `-R "${{ github.repository }}"`, so it no longer depends on the working directory. Recovery: dispatch run #6 as stage 2 with resume_run_id = run #5 (47016431809) — do NOT restart stage 1, the artifact is there.
   8. **Resume stages must initialize depot_tools.** Run #6 (stage 2, 3 Dec
   2026, 13:40 PKT) FAILED after 42m 49s at "Generate build files (gn
         gen)": "python3_bin_reldir.txt not found. need to initialize
         depot_tools by running gclient or update_depot_tools" — gn never ran.
         Cause: the fresh-start fetch step initializes depot_tools via gclient
         sync, but resume stages skip fetch, so the fresh depot_tools clone was
         never initialized. Fixed 3 Dec 2026: the "Install depot_tools" step now
         runs update_depot_tools.bat on every stage. Recovery: run #7 as stage 2
         again, resuming from run #5's artifact (47016431809) — run #6 uploaded
         nothing, so the resume point is still run #5.
9. **Stale precompiled headers break resume stages.** Run #8 (stage 3,
   3 Dec 2026, 22:12 PKT) FAILED after only 31m 5s at "Compile
   (time-boxed)" (2m 22s, 65 steps failed, 36,411 left): "vcruntime.h
   modified since v8_cc.pch was built" — the PCH restored from run #7's
   artifact was built against that runner's older MSVC headers, while
   this runner's headers are newer, so every V8-bindings target using
   the PCH failed instead of rebuilding it. This is not a code error, it
   is toolchain drift between runners. First fix (4 Dec 2026) deleted
   all `*.pch` under `out/Default` before Compile, but run #9 (stage 3,
   4 Dec 2026, 10:18 PKT) then FAILED after 33m 57s: compile ran only
   1m 12s and 61 steps failed with "unable to read PCH file
   ...\v8_cc.pch: no such file or directory" — ninja did not rebuild
   the deleted PCH. Superseding fix (5 Dec 2026): PCH is now disabled
   outright with `enable_precompiled_headers=false` in GN_ARGS (as in
   official Chromium builds), and the delete-PCH step is removed, so
   no stage depends on a PCH surviving a runner change. Recovery:
   dispatch run #10 as stage 3 with resume_run_id = run #7
   (47100895596) — runs #8 and #9 uploaded nothing, so the resume
   point is still run #7 (artifact expires 7 Dec 2026, ~22:08 PKT).
10. **Auto-chaining — VERIFIED 3 Dec 2026.** Run #7's "Dispatch next
   stage" step succeeded and stage 3 auto-dispatched as run #8
   (47159750965, 22:12 PKT). `gh workflow run` with `-R` from
   `GITHUB_TOKEN` does trigger the next run. If a later stage fails to
   dispatch, resume manually (see items 7–9).
11. **Final output.** When a stage exits 0, confirm `mini_installer.exe`
   exists in the `daf-browser-installer` artifact and record its size
   (estimate 120–170 MB).
12. **Run #17 patch-apply failure — CRLF patches, NOT a version
   mismatch (8 Dec 2026).** Stage 1 failed in step 10 ("Apply DAF
   patches", 0s): `error: patch failed:
   chrome/app/chromium_strings.grd:294, patch does not apply`.
   The patches were correct — all four apply cleanly to the exact
   147.0.7727.101 files (verified with `git apply --check` + full
   apply, applied tree byte-identical to `daf-patches/work/stage/`).
   Root cause: the DAF repo had no `.gitattributes`, so on the
   Windows runner (Git for Windows, `core.autocrlf=true`)
   `actions/checkout` converted the `.patch` files to CRLF, and a
   CRLF patch cannot apply to LF Chromium files (reproduced exactly,
   same `:294` error). Fix: repo-root `.gitattributes` with
   `*.patch text eol=lf`, plus a CR-strip in the patch step as
   defence in depth. The step is now also idempotent: resume stages
   restore a tree that already has the patches, so applied patches
   are skipped (`git apply --check --reverse`) instead of failing
   the run. Recovery: re-dispatch run #18 as stage 1 (fresh start —
   run #17 uploaded nothing).

13. **Run #20 stylelint failure — daf_dashboard.css formatting, NOT a
   code bug (9 Dec 2026).** Stage 3 failed in step 12 ("Compile
   (time-boxed)", 30m): the `//chrome/browser/resources/new_tab_page:
   lint_css` target failed — Chromium's stylelint reported 649 errors,
   all in the generated `daf_dashboard.css` (lines ~14–275), rules
   `@stylistic/declaration-block-semicolon-newline-after` and
   `rule-empty-line-before`. No C++ error anywhere in the log; the
   build stopped at 1,218/37,827 steps. Root cause: the dashboard CSS
   was written mostly as single-line rules (`* { box-sizing:
   border-box; }`, no blank lines between rules), which Chromium's
   lint config forbids. Fix: `03-daf-dashboard.patch` regenerated
   with the CSS reformatted to Chromium style (one declaration per
   line, blank line before each rule, single quotes, `#ffffff` →
   `#fff`) — formatting only, no selector/property/value changed
   (verified by AST comparison, 0 diffs). Verified locally with the
   real stylelint 17.0.0 + `@stylistic/stylelint-plugin` 5.0.0 and
   Chromium's exact `stylelint.config_base.mjs` from 147.0.7727.101:
   the old file reproduces exactly 649 errors, the new file reports
   0 problems; the regenerated patch was proven by control
   (regenerating with the old CSS reproduces the old patch
   byte-for-byte), and the new patch `git apply --check` passes with
   the applied tree byte-identical to `work/stage/`. Recovery:
   re-dispatch stage 3 resuming from run #19's build-artifact
   (expires ~13 Dec 2026) — do NOT restart from stage 1, and do NOT
   re-run stage 3 without the fix (it fails the same way).

14. **Run #21 patch-apply failure — CHANGED patch on a patched tree,
   NOT a bad patch (10 Dec 2026).** Stage 3 retry (run #21, resuming
   from run #19) failed in step 10 ("Apply DAF patches", 26m) at
   `03-daf-dashboard.patch`: `patch failed: .../BUILD.gn:22`,
   `.../new_tab_page.gni:10`, `.../new_tab_page_ui.cc:767`,
   `.../build_webui.gni:154` ("patch does not apply") plus
   "already exists in working directory" for the 8 new files
   (daf_dashboard.css/html/ts, daf_logo.png, 4 woff2). 01 and 02
   skipped correctly ("Already applied"), 04 never reached; gn gen
   and compile never ran, no artifact. Root cause: the restored tree
   already held the OLD patch 03 (commit 45527f4), and the new patch
   03 (commit 06013b6, the stylelint reformat) differs only in the
   CSS content — so the run #17 idempotency check
   (`git apply --check --reverse` on the NEW patch) fails (tree has
   old CSS) and the forward apply fails too (every other hunk is
   already applied). The check only handles an IDENTICAL patch, not
   a CHANGED one. (A monitor report blamed a "daf-css.patch" on
   `browser_view.cc` — no such patch file exists and no patch
   touches that file; the job log above is the true error.) Fix: the
   patch step is now revert-then-apply — per patch: skip if the
   reverse-check passes (same version), apply if the forward-check
   passes (fresh tree), else fetch the patch version at the
   resume-base commit (head SHA of the resume run via `gh api`,
   checkout now `fetch-depth: 0` so history exists), revert it, then
   apply the new version; any state it cannot explain fails loudly
   with the patch named, and a failed new apply restores the old
   version before exiting. No `.patch` file changed. Verified in
   local simulation against authentic 147.0.7727.101 baselines (all
   22 modified files fetched from the chromium mirror): the OLD step
   reproduces run #21's failure line-for-line (same files, same
   line numbers); the NEW step exits 0 on the changed-patch resume
   (01/02 skip, 03 reverts + applies, 04 skips) with the tree
   byte-identical to `work/stage/` (all 32 files), and also passes
   the fresh-tree and same-version-resume paths. Recovery:
   re-dispatch stage 3 resuming from run #19's build-artifact
   (expires ~13 Dec 2026 ~03:17 PKT) — do NOT restart from stage 1,
   and do NOT re-run stage 3 without this fix.

15. **Run #24 stage 5 CANCELLED at the job cap — slow restore, NOT a
   build error (11 Dec 2026, ~05:55 PKT).** Run 48623975688 ran 5h 50m
   and GitHub cancelled it at the 350-minute job cap. Step times (API):
   restore previous artifact 70.6 min + extract 12.1 min + setup ~4
   min, then compile ran 262.8 min and was killed 8 min short of its
   4h 30m box; zip/upload/dispatch never ran, 0 artifacts, stage 6
   not dispatched. Patches + gn gen both PASSED. Worst-case maths:
   87 (restore+setup) + 270 (compile) + 15 (zip) = 372 min > 350 cap,
   so the stage could not fit even if compile had finished. Fix:
   job `timeout-minutes` 350 → 360 (GitHub-hosted maximum) and retry
   stage 5 with compile box 14400s (4h 00m): worst case
   87 + 240 + 15 = 342 min < 360. The 14400s box propagates to later
   stages through the auto-dispatch inputs. Recovery: re-dispatch
   stage 5 resuming from run #23's build-artifact (48560086502,
   33,726,061,523 bytes, NOT expired, expires 2026-12-14T19:01:17Z
   = ~15 Dec 00:01 PKT) — do NOT restart from stage 1.

16. **Run #26 stage 6 ESLint failure — unnecessary type assertions in
   daf_dashboard.ts, NOT a code bug (11 Dec 2026).** Run 48731042282
   failed at 495/17,678 steps in the `lint_ts` target: exactly 5
   `@typescript-eslint/no-unnecessary-type-assertion` errors, all in
   `daf_dashboard.ts`, no C++ error. Fix: removed the 5 unnecessary
   `as ...` assertions (lines 235, 240, 358, 472 and the
   `under.closest(...)` assertion at 1158) — assertion removal only,
   no logic change; patch 03 regenerated (518,319 bytes, only the TS
   section differs; control proof: regenerating with the old TS
   reproduces the previous patch byte-for-byte). Verified locally with
   Chromium 147's pinned toolchain (eslint 9.20.1,
   @typescript-eslint 8.46.1, TypeScript 5.9.3 + lib.dom patch,
   `tsconfig_base.json` strict flags): old file reproduces exactly 5
   errors, new file 0 problems, `tsc --noEmit` clean. Note: the
   transcribed build log listed the 5th error at 486:14
   (`PHONETIC_MAP[e.key] as string`, line 488 in the file) — that
   assertion is REQUIRED under `tsconfig_base.json`
   (`noUncheckedIndexedAccess`: removing it is a tsc error,
   string|undefined not assignable to string), so it was kept; the
   faithful local reproduction flags the `closest()` assertion
   instead, which was removed (tsc-safe either way). Recovery:
   re-dispatch stage 6 resuming from run #25's build-artifact
   (expires ~15 Dec 11:43 PKT) — the revert-then-apply workflow
   handles the changed patch 03. If lint_ts still flags line 488,
   the fix is a const-binding refactor of that lookup (behaviour
   identical), NOT assertion removal.
17. **Run #27 stage 6 retry — truncated artifact download (11 Dec
    2026).** The ~31 GB build-artifact download arrived truncated:
    7-Zip extract failed with "Unexpected end of archive" (data error
    in one .git pack file inside), compile never ran, no artifact,
    stage 7 never dispatched. Disk space was fine (D: 157.8 GB
    free) and the artifact on GitHub was NOT corrupt — run #26 had
    extracted the same artifact successfully. Transient download
    truncation. Fix: the Extract step now checks the 7z exit code;
    on failure it deletes the partial tree + zip, re-downloads the
    artifact once with `gh run download` (GH_TOKEN from
    secrets.GITHUB_TOKEN) and extracts again, throwing only if the
    second extract also fails. Worst case adds ~50 min, still inside
    the 360-min cap with a 4h compile box. Recovery: re-dispatch
    stage 6 resuming from run #25's build-artifact (expires ~15 Dec
    11:43 PKT).
18. **Run #29 stage 7 — incomplete `ui::ColorRecipe` in
    `daf_color_mixer.cc` (12 Dec 2026).** The `mixers:daf_color_mixer`
    target failed at 1580/8634 steps with exactly 19 errors, all
    "no viable overloaded '='" with note "type 'ColorRecipe' is
    incomplete", one per `mixer[...] = {SkColorSetRGB(...)}`
    assignment. Root cause (proven against authentic 147.0.7727.101
    headers): `ui::ColorMixer::operator[]` returns `ColorRecipe&`,
    but `ui/color/color_mixer.h` only forward-declares
    `class ColorRecipe;` — the definition lives in
    `ui/color/color_recipe.h`, which our .cc never included, so the
    converting constructor `ColorRecipe(const ColorTransform&)` and
    the assignment operators were unavailable at the 19 assignment
    sites. Stock `chrome_color_mixer.cc` includes
    `"ui/color/color_recipe.h"` (line 23) alongside
    `"ui/color/color_mixer.h"`. Fix: one line —
    `#include "ui/color/color_recipe.h"` in `daf_color_mixer.cc`
    (alphabetical position, after `color_provider.h`); no color
    value, logic, or other file changed. Latent bug, not a
    regression: the target was only first built at stage 7.
    Verified locally with g++ 13.3 `-fsyntax-only` against the real
    147 headers (color_recipe/mixer/provider/transform/id,
    chrome_color_id, color_provider_key) plus minimal stubs for
    base/*, Skia and gfx (a full clang build is not feasible
    locally): old file reproduces 24 "invalid use of incomplete
    type 'class ui::ColorRecipe'" errors (g++ wording for the same
    failure), new file **0 errors, exit 0**. Patch 04 regenerated
    (6,453 bytes; only the `daf_color_mixer.cc` section differs —
    control proof byte-for-byte). Recovery: re-dispatch stage 7
    resuming from run #28's build-artifact (expires ~15 Dec 21:16
    PKT) — the revert-then-apply workflow handles the changed
    patch 04.
19. **Installed Phase 1 build — blank new tab, `daf_dashboard.js`
    missing from the pak (14 Dec 2026).** Hayat installed the
    v1.0.0-phase1 release on Windows: taskbar pin prompt "DAF
    Browser" + D logo OK, frame DAF green tint OK, but every new tab
    opened blank white — no DAF Dashboard. Root cause (proven from
    the Chromium 147 sources): `optimize_webui = !is_debug`
    (`ui/webui/webui_features.gni`), so the release build
    (`is_debug=false`) runs the WebUI optimizer, which bundles only
    the `optimize_webui_in_files` entry points (`new_tab_page.js` +
    `lazy_load.js`) and their imports into the GRD/pak;
    `daf_dashboard.ts` is imported by nothing, so its compiled
    `daf_dashboard.js` never reached the pak, the module script in
    `daf_dashboard.html` 404d and `#dashboard` stayed empty. The
    README's "unbundled TS path is expected" assumption was wrong —
    `optimize_webui` is unset in the GN args, so it takes the
    Chromium default (`true` for release builds). TrustedTypes CSP
    verified NOT the cause (same `kDefaultTrustedTypesPolicies` +
    policy-name pattern Brave uses). Fix: one entry —
    `"daf_dashboard.js"` added to `optimize_webui_in_files` in the
    NTP `BUILD.gn` (with a comment naming the trap); no other file
    changed. Patch 03 regenerated (518,934 bytes; only the BUILD.gn
    section differs — control proof: regenerating with the old
    BUILD.gn reproduces the previous patch byte-for-byte;
    `git apply --check` passes on the 147.0.7727.101 baseline and
    the applied tree byte-matches `work/stage/` for all 12 files).
    Recovery: re-dispatch stage 9 resuming from run #30's
    build-artifact (49003251982, 34.2 GB, expires ~17 Dec 03:04
    PKT) with `compile_timeout_seconds=14400` — the
    revert-then-apply workflow handles the changed patch 03; only
    the NTP bundle + relink should rebuild. The dashboard can only
    be proven on the installed Windows build.

20. **Run #33 (stage 9, 14 Dec 2026) FAILED — bundle_js.py
    `AssertionError: 3+ input files not supported`.** The item-19
    fix was the wrong approach: Chromium 147's
    `ui/webui/resources/tools/bundle_js.py` line 149 hard-codes
    `assert len(js_module_in_files) < 3` — the bundler supports
    max 2 entry points (2 outputs + 1 shared chunk), so a third
    `optimize_webui_in_files` entry can NEVER work. Patch step +
    `gn gen` passed; compile died ~55 s in; no artifact, no stage
    10. Fix: `optimize_webui=false` added to the GN_ARGS in
    staged-build.yml (commented in the file) — no bundling at all,
    every WebUI TS file served unbundled via the debug path; only
    chrome:// pages are affected, web pages are not, and the build
    is faster (no bundle/minify). Recovery: re-dispatch stage 9
    resuming from run #30's build-artifact (49003251982, expires
    ~17 Dec 03:04 PKT) with `compile_timeout_seconds=14400` on the
    new HEAD; revert-then-apply handles the (unchanged) patch 03.

21. **Tag trigger REMOVED (15 Dec 2026, before the v1.0.1-phase1
    release).** The `push: tags: 'v*'` trigger is gone from
    staged-build.yml — the workflow now runs on manual dispatch
    only. Reason: publishing v1.0.0-phase1 fired run #32, a rogue
    fresh stage-1 chain on old code that blocked run #33 via the
    concurrency group until cancelled (14 Dec, ~15:38 PKT). Hayat
    approved the proper release flow ("jaise teek kam hota hai
    karo", 15 Dec 10:20 PKT): new tag v1.0.1-phase1 for the fixed
    installer (never silently replace bytes under v1.0.0-phase1),
    trigger removed first so the new tag cannot start a build.

22. **New-tab crash in the run #34 build (15 Dec 2026) + bundling
    fix.** The run #34 installer crashed every new tab (Aw, Snap!
    RESULT_CODE_KILLED_BAD_MESSAGE, even on Reload, in a fresh
    profile too — so a build bug, not profile data). chrome://settings
    and the Guest page worked, so the crash is NTP-only. Pak
    inspection of the run #34 installer (sha256-verified, opened
    locally) proved the Dashboard files ARE in resources.pak and
    valid (HTML/CSS/JS/fonts/PNGs all fine, JS syntax OK, CSP
    override correct against Chromium 147 source) — so the crash is
    a runtime issue, and the only functional difference from the
    non-crashing run #31 build is optimize_webui=false. Fix
    (Hayat approved 15 Dec 14:01 PKT): optimize_webui=false removed
    (bundling back ON), and daf_dashboard.js takes lazy_load.js's
    slot in optimize_webui_in_files (patch 03 regenerated, 519,505
    bytes, sha256 4a076b9e…; HTML now loads daf_dashboard.rollup.js),
    so the bundle has exactly 2 entries and stays inside the
    bundle_js.py limit. Next: stage-9 run #35 resuming from run #30's
    build-artifact (49003251982, expires ~17 Dec 03:04 PKT) with
    `compile_timeout_seconds=14400` on the new HEAD; revert-then-apply
    handles the changed patch 03.

23. **Run #36 failed: corrupt binary patch in patch 03 v2 (16–17 Dec 2026)
    + patch 03 v3 + patch guard.** Run #36 (stage 9, commit 889ab8e7,
    Template v2 Dashboard + full branding + Settings redesign) failed
    16 Dec 23:07 PKT after ~34 min, exit 1 — compile error:
    `chrome/browser/resources/new_tab_page/fonts/sora-latin.woff2`
    missing, no rule to make it. Root cause (proven from the job log
    and reproduced locally with git 2.43): patch 03 v2 was
    hand-assembled and its 5 binary hunks (daf_logo.png + 4 woff2
    fonts) were missing the blank line git requires after each
    "HcmV?d00001" trailer line. `git apply` reports "error: corrupt
    binary patch" for the first such hunk yet still exits 0, applies
    all text hunks, and silently drops ALL binary files — so BUILD.gn
    listed fonts that did not exist. The v2 verification missed it
    because it checked the exit code, not stderr. Fix (17 Dec):
    patch 03 v3 (530,986 bytes, sha256 7812073e…), content byte-identical
    to v2 (same text hunks, same font/logo bytes, decoded from v2 and
    verified by size + magic), regenerated with real
    `git diff --binary` so every binary hunk is properly terminated;
    verified by `git apply --check` (exit 0, EMPTY stderr), real apply
    (all 12 files byte-match), and reverse-apply/re-apply. A new
    "Verify DAF patch files landed" step now runs right after "Apply
    DAF patches" and fails loudly naming any missing dashboard/logo/
    font file, so a silent partial apply can never burn a 4h compile
    again. Run #30's build-artifact expired 17 Dec 03:04 PKT, so the
    next build is a FRESH stage-1 chain (no resume point; 15–35 h).

## Open questions

- Artifact-storage enforcement for public repos (see checklist item 2).
- Exact stage count / wall time for DAF's own patch set — the first full
  run is the measurement (ungoogled's 15–35 h is for its patch set).
- `windows-2022` retirement date / D: drive future — re-validate per image.
- PGO (`chrome_pgo_phase=0` now): first releases are slightly slower than
  official Chrome; evaluate turning PGO on once the pipeline is stable.
- Google API keys for Sync: needed later for sign-in/sync, not for the
  first build. No keys in this repo, ever.
- MSIX packaging and SignPath signing are separate jobs (Phase 3), not
  part of this workflow.
