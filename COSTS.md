# Measured run costs

Everything below comes from our own run logs from December 2, 2026 (America/New_York). Each row is one real run, build or release. Nothing is estimated. The same data is in `data/*.csv`.

## How to read these tables

- **Platform usage** is the `usageTotalUsd` the Apify run object reported once the run had settled. That is what the account pays for compute, storage operations and transfer, and it is the real cost of the run.
- **Events recorded** is the `chargedEventCounts` field of the run. **List charge** is those counts times the Actor's pay-per-event list prices at the time of the run.
- These were all our own test runs, so the event charges were recorded but **not billed** (`accountedChargedEventCounts` was 0 on every one). The list charge is what an outside user would have been asked to pay at list price for the same run. It is not income, and it says nothing about how many people run anything.
- **Usage as % of list charge** is platform usage divided by the list charge. It is a pricing sanity check: if one event costs you most of its own price in compute, the price is too low for that case.
- Memory is the memory the run was started with. "n/a" means the log did not record it. Times are Eastern. A blank time means the log gave the day but not the time.
- Actor kinds are described, not named, so that you can match them to your own Actors.

Rows that are free (demo runs, skipped rows, failed items) still cost compute. See R08, R16, R22 and R28. R34 ran with no pricing configured at all and still reported $0.001373.

## 1. Runs

| ID | Time (ET) | Actor kind | MB | Scenario | Rows | Events recorded | List charge, USD | Platform usage, USD | Usage as % of list charge |
|---|---|---|---|---|---|---|---|---|---|
| R01 | 10:17 AM | text and file Base64 converter | 256 | encode 1 short text | 1 | text-converted:1 | 0.0005 | 0.00015475 | 30.9 |
| R02 | 10:17 AM | text and file Base64 converter | 256 | 3 texts, 1 invalid (free error row) | 3 | text-converted:2 | 0.001 | 0.00015982 | 16.0 |
| R03 | n/a | text and file Base64 converter | 256 | 1 text, 1 public file, 1 blocked private URL | 3 | text-converted:1;file-converted:1 | 0.0015 | 0.00016246 | 10.8 |
| R04 | 3:01 PM | file downloader | 256 | default input, 2 files saved | 2 | apify-actor-start:1;file:2 | 0.00205 | 0.00027897 | 13.6 |
| R05 | 3:01 PM | file downloader | 256 | 4 image URLs into one ZIP | 4 | apify-actor-start:1;file:4 | 0.00405 | 0.0002626 | 6.5 |
| R06 | 11:01 AM | file downloader | 256 | default input, 2 files saved (previous build) | 2 | apify-actor-start:1;file:2 | 0.00205 | 0.00028909 | 14.1 |
| R07 | 11:01 AM | file downloader | 256 | 4 image URLs into one ZIP (previous build) | 4 | apify-actor-start:1;file:4 | 0.00405 | 0.00026562 | 6.6 |
| R08 | 10:34 AM | Python code runner for dataset rows | 256 | built-in demo input, 5 rows in, 4 out | 5 | none | 0 | 0.00032475 | n/a |
| R09 | 10:34 AM | Python code runner for dataset rows | 256 | identity function over 1 row | 1 | code-run:1;result-rows-100:1 | 0.004 | 0.00020374 | 5.1 |
| R10 | 1:04 PM | Python code runner for dataset rows | 256 | group-by over 3 rows, 2 out | 3 | code-run:1;result-rows-100:1 | 0.004 | 0.00018994 | 4.7 |
| R11 | 7:43 AM | Python code runner for dataset rows | 256 | 50 rows from a dataset, 2 columns added | 50 | code-run:1;result-rows-100:1 | 0.004 | 0.00083469 | 20.9 |
| R12 | 7:43 AM | Python code runner for dataset rows | 256 | 3 rows, 1 s timeout, one row ignores the signal and is killed | 3 | code-run:1;result-rows-100:1 | 0.004 | 0.00033925 | 8.5 |
| R13 | 7:44 AM | Python code runner for dataset rows | 1024 | pip install pandas, 3 rows through a DataFrame | 3 | code-run:1;result-rows-100:1;packages-installed:1 | 0.008 | 0.00074034 | 9.3 |
| R14 | n/a | dataset flatten and export | 256 | 20 rows, flatten, CSV export file | 20 | item-output:20;input-items-1000:1;file-export:1 | 0.0095 | 0.00074987 | 7.9 |
| R15 | n/a | dataset flatten and export | 256 | 8 rows from a CSV URL, XLSX export file | 8 | item-output:8;input-items-1000:1;file-export:1 | 0.0065 | 0.000317 | 4.9 |
| R16 | n/a | dataset flatten and export | 256 | default console input (demo rows) | 4 | none | 0 | 0.000271 | n/a |
| R17 | n/a | social feed API client | 256 | 3 posts for one account (default input) | 5 | apify-actor-start:1;item:4 | 0.00325 | 0.000282 | 8.7 |
| R18 | n/a | social feed API client | 256 | 40 unknown handles, 12 lookups fit the cost cap | 40 | apify-actor-start:1 | 0.00005 | 0.000533 | 1066.0 |
| R19 | n/a | social feed API client | n/a | 13 rows, stopped by the $0.01 cap | 13 | apify-actor-start:1;item:12 | 0.00965 | 0.000329 | 3.4 |
| R20 | 12:22 PM | GitHub search API client | 512 | 1 query, 10 repository rows | 10 | result-row:10 | 0.006 | 0.000271 | 4.5 |
| R21 | 12:22 PM | GitHub search API client | 512 | 1 query, 1 repository row | 1 | result-row:1 | 0.0006 | 0.000223 | 37.2 |
| R22 | n/a | list cleaner (dedupe, email checks) | 256 | built-in sample, 3 rows | 3 | none | 0 | 0.000332 | n/a |
| R23 | n/a | list cleaner (dedupe, email checks) | 256 | 5 rows in, 2 duplicates dropped, 3 out | 3 | row:3 | 0.0012 | 0.000476 | 39.7 |
| R24 | n/a | list cleaner (dedupe, email checks) | 256 | 500-row dataset, stopped by the $0.02 cap at 50 rows | 50 | row:50 | 0.02 | 0.000894 | 4.5 |
| R25 | 10:48 AM | video frame extractor (ffmpeg) | 2048 | 6 JPEG frames plus a contact sheet from a short clip | 7 | frame-extracted:6;contact-sheet:1 | 0.012 | 0.001431 | 11.9 |
| R26 | 10:49 AM | video frame extractor (ffmpeg) | 2048 | 6 WebP frames plus a sheet from a 30 s clip | 7 | frame-extracted:6;contact-sheet:1 | 0.012 | 0.000915 | 7.6 |
| R27 | 10:48 AM | video frame extractor (ffmpeg) | 2048 | cap of $0.006 reached after 2 frames plus the sheet | 3 | frame-extracted:2;contact-sheet:1 | 0.006 | 0.001105 | 18.4 |
| R28 | 10:48 AM | video frame extractor (ffmpeg) | 2048 | 4 unsupported or invalid URLs (all skipped) | 4 | none | 0 | 0.000895 | n/a |
| R29 | 10:47 AM | media converter (ffmpeg) | 4096 | 5 s clip to MP3 | 1 | audio-minute:1 | 0.002 | 0.001715 | 85.8 |
| R30 | n/a | media converter (ffmpeg) | 4096 | 5 s clip to 480p MP4 | 1 | video-minute-sd:1 | 0.008 | 0.002116 | 26.4 |
| R31 | n/a | media converter (ffmpeg) | 4096 | 5 s clip to GIF | 1 | gif:1 | 0.01 | 0.002559 | 25.6 |
| R32 | n/a | media converter (ffmpeg) | 4096 | 60 s 1080p video, two-pass size-target to 25 MB MP4 | 1 | video-minute-hd:1 | 0.03 | 0.023418 | 78.1 |
| R33 | n/a | media converter (ffmpeg) | 4096 | 2 files with a $0.01 cap: 1 converted, 1 skipped as over the cap | 2 | video-minute-sd:1 | 0.008 | 0.000919 | 11.5 |
| R34 | 2:07 PM | throttled HTTP fetcher (1 request per second) | 256 | 20 URLs, 1 request per second, 5 rows per URL | 100 | none | 0 | 0.001373 | n/a |

Notes on single rows:

- R18: forty unknown handles produced forty free error rows and one start event, and the run cost more in compute than that one event. Free error paths are not free to run.
- R27 and R33: a per-run cost cap stops the Actor early or skips rows once the next event would go over it (R33's second file was skipped as `cost_limit`). If the cap leaves less than one event's price, the Actor skips that row.
- R29 to R33: the event prices shown are the ones in force at the time of the run. Prices on that Actor have been changed since.
- R32 is the one that matters for pricing. A 60 second 1080p two-pass conversion used 78.1% of its event price in compute, while the 5 second clips (R29 to R31) used between 25.6% and 85.8%. The long run's usage was about 9 to 14 times the cost of the 5 second runs. Wall time, not output size, is what the platform bills: this run took 107.833 s of wall time, which includes download, upload and start-up.

## 2. Builds

| ID | Actor kind | What was built | Compute units | Platform usage, USD | Duration, s |
|---|---|---|---|---|---|
| B01 | text and file Base64 converter | Docker build, Python base image | 0.004293 | 0.00085867 | n/a |
| B02 | file downloader | Docker build, Python base image | 0.00634222 | 0.00126844 | 5.708 |
| B03 | file downloader | Docker build, Python base image, build cache used | 0.00689667 | 0.00137933 | n/a |
| B04 | Python code runner for dataset rows | Docker build, Python base image | 0.00445667 | 0.00089133 | n/a |
| B05 | Python code runner for dataset rows | Docker build, Python base image | n/a | 0.00089511 | n/a |
| B06 | media converter (ffmpeg) | Docker build that installs ffmpeg with apt | 0.061911 | 0.012382 | 55.72 |
| B07 | video frame extractor (ffmpeg) | Docker build that installs ffmpeg with apt | n/a | 0.012083 | n/a |
| B08 | video frame extractor (ffmpeg) | rebuild after a code change, apt layer cached from B07 | n/a | 0.002096 | n/a |
| B09 | speech synthesis | build that FAILED input-schema validation before the image started | 0.00111 | n/a | 1 |

- Plain Python image builds cost between $0.00086 and $0.0014 (B01 to B05).
- Builds that install ffmpeg with apt cost about $0.012 (B06 and B07), roughly 9 to 14 times as much. A rebuild after a code change with the apt layer cached cost $0.0021 (B08).
- A build that fails input-schema validation fails in about a second and costs 0.00111 compute units (B09). Validate `input_schema.json` locally before you push.
- Compute units are memory in GB times hours. The compute units in B02 and B06 match a 4 GB build for the logged durations (5.708 s and 55.72 s). That is our arithmetic on the logged numbers; the logs did not record the build memory.

## 3. What one safe release cost

One safe release is: one build under a pending tag, then two capped smoke runs, then moving `latest`. Totals are platform usage only.

| ID | Release | Build, USD | Smoke 1, USD | Smoke 2, USD | Total, USD |
|---|---|---|---|---|---|
| S01 | Base64 converter update (1 build, 2 smokes) | 0.00085867 | 0.00015475 | 0.00015982 | 0.00117323 |
| S02 | file downloader update (1 build, 2 smokes) | 0.00137933 | 0.00028909 | 0.00026562 | 0.00193404 |
| S03 | file downloader update (1 build, 2 smokes) | 0.00126844 | 0.00027897 | 0.0002626 | 0.00181001 |
| S04 | Python code runner update (1 build, 2 smokes) | 0.00089133 | 0.00032475 | 0.00020374 | 0.00141983 |
| S05 | Python code runner update (1 build, 2 smokes) | 0.00089511 | 0.0003233 | 0.00018994 | 0.00140836 |

Across these five releases the whole safe-release routine cost between $0.0012 and $0.0019 in platform usage. The routine is cheap enough to run every time.

## 4. Summary of what the numbers say

- A normal 256 MB smoke run in this set cost between $0.00015 (R01) and $0.0014 (R34) in platform usage.
- The largest costs in this set were the two ffmpeg image builds ($0.012 each) and one long video conversion ($0.0234).
- Run the case you plan to price, read `usageTotalUsd` once the run has settled, then decide the price.

## What is not in these tables

Only numbers with a run log behind them are here. We have not measured idle cost, storage over time, proxy cost, memory above what is shown, or runs from users other than us. Platform prices and plans change, so check your own usage numbers before you rely on ours.
