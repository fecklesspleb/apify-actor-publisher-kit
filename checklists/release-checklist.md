# Safe-release checklist (updating a live Actor)

The pattern: keep a way back, build under a tag that is not `latest`, test with a spending cap, move `latest` only after the tests pass, then check the public page. It cost between $0.0012 and $0.0019 per release in our runs (see `COSTS.md`, section 3).

Set your token in an environment variable and send it in an `Authorization: Bearer` header, never in a URL. Do not paste it into logs or notes.

## Before you touch anything

- [ ] The package you are about to push is the package that was tested: compare its SHA-256 with the one in the QA report.
- [ ] A reviewer other than the author has passed it (see `qa-checklist.md`). No open Medium or higher issues.
- [ ] Check your own release log for an earlier entry for this version, so you do not push it twice.
- [ ] Write the release down first: package hash, approver, time, rollback tag name. Then push. If something fails, the note is already there.
- [ ] Read the live Actor: current tags (`latest` and any older ones), `isPublic`, `isSourceCodeHidden`, and the current pay-per-event prices.
- [ ] Prices in the README match the live prices, character for character on the price lines. Do not change prices in a code release (see `api-gotchas.md` on notice periods).
- [ ] Description is 300 characters or fewer. Every input-schema property has a `description`.

## Push

1. [ ] Tag the build that is `latest` right now with a rollback tag, for example `rollback-pre-<change>-<date>`. A tag can sit on only one build, so use a new name each time.
2. [ ] Upload the new source to the version with a build tag that is **not** `latest` (for example `pending-<change>-<date>`). Check the uploaded file list: no tests, no notes, no secrets, nothing excluded by `.actorignore` slipped in.
3. [ ] Build it. It should finish as SUCCEEDED and `latest` should still point at the old build.
4. [ ] Run capped smokes against the pending tag (see below).
5. [ ] Only after every smoke passes: move `latest` to the new build.
6. [ ] Check the public side (below).
7. [ ] Record the build ID, the run IDs, what each run proved, and the spend.

## Capped smokes

Start every run with a small memory, a short timeout and `maxTotalChargeUsd`. Use the build **tag** in the `build` parameter, not a build ID (an ID was refused with a 403 `unknown-build-tag` in our runs).

- [ ] **Default input.** Run with the exact input the Console form gives a first-time user. This catches the Actor that works for you and fails for everyone else.
- [ ] **One normal paid run.** Read the dataset rows, not just the status. A run can say SUCCEEDED and write nothing useful.
- [ ] **One failure case.** A bad item should become a free error row and let the other items finish. Check no event was recorded for it.
- [ ] **A cap case**, if your Actor honours the cap: a cap that fits one event, to see the second row skipped cleanly.
- [ ] For each run, read `chargedEventCounts` again after a short wait. Event counts and dataset items can read back as 0 for a moment after the run finishes.
- [ ] Size the cap for the case. If the cap leaves less than the price of one event, an Actor like ours skips the row as over the cap (R33 in `COSTS.md`).
- [ ] If a run needs input from a key-value store or dataset, use the input-schema resource picker so that the run gets read permission. A store ID typed by hand can come back `Forbidden` under limited permissions.

Roll back: move `latest` back to the rollback tag's build.

## After `latest` moves

- [ ] The Store page returns HTTP 200 and contains the price wording you expect, and none of the wording you removed.
- [ ] An unauthenticated `GET /v2/acts/<user>~<name>` shows `isPublic: true`, `isSourceCodeHidden` as intended, and `latest` on the new build.
- [ ] The pay-per-event prices are unchanged (read them back; do not send a price update).
- [ ] The release log has the spend.

## Making a private Actor public for the first time

- [ ] Title and categories are set (the API needs both to make an Actor public).
- [ ] Pay-per-event prices were set and tested while the Actor was private. Changing prices after it is public needs notice.
- [ ] Count your public publishes for the day before you start (see `api-gotchas.md`).
