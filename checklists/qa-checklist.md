# QA checklist for an Actor release

Written from the test plans we used for our own Actors. A plan is a table of checks with a result for each one: PASS, FAIL or UNTESTED. Say what you did not test.

## 0. Identity

- [ ] Package name, version and SHA-256 are written at the top of the report.
- [ ] The tester is not the author.
- [ ] Date, time and time zone of the test.

## 1. Compare with what is live

- [ ] Read the live Actor and Store page with no login (the public API). Note price lines, description and input fields that users already see.
- [ ] List every difference between the new package and what is live. Each one is either intended or a bug.

## 2. Inputs and failure behaviour

For each way the input can go wrong, the expected behaviour is the same: a free error row for that item, exit code 0, the other items still processed, and a run summary that says what happened.

- [ ] Empty input and default input.
- [ ] One bad item between two good ones (good, bad, good).
- [ ] Wrong type, missing field, value outside the allowed range.
- [ ] Items that must be refused: private or local network addresses, oversized downloads, unsupported sites.
- [ ] A slow or hanging source: a timeout that the Actor enforces itself.
- [ ] Unusual text: invalid Unicode, other character encodings, very long values.
- [ ] Repeated items (does it deduplicate, and does it say so).

## 3. Regression

- [ ] Re-run every case that failed in an earlier round and every example in the README.
- [ ] Quote the README's example input and check the output it shows.

## 4. Charging

- [ ] Each event fires the right number of times for a known input (count them by hand first).
- [ ] No event for error rows, skipped rows or demo runs.
- [ ] The cap stops the run cleanly.
- [ ] Prices in the README equal the live prices.
- [ ] A measured run for each priced event: platform usage compared with the event price (see `COSTS.md`).
- [ ] Worst-case input: the longest, slowest or largest input the schema allows, and what it costs.

## 5. Shipped files

- [ ] Uploaded file list has no tests, evidence, notes, hand-off files, or secrets.
- [ ] No access tokens, keys, internal paths, private names or e-mail addresses that you did not mean to publish.
- [ ] Licences for anything bundled are included.
- [ ] README: no claims you did not test, no links the Store terms forbid, price lines match the live Actor.
- [ ] Description is 300 characters or fewer.

## 6. Result

Use one of these and list the issues:

- **PASS**: no open issue above Low.
- **PASS WITH NOTES**: Lows are open and listed; nothing blocks release.
- **FAIL**: at least one Medium or higher issue is open.

Always add an **UNTESTED** list. A pass that withdraws later (because a later round found something) should say so in the history, not be edited away.
