# Apify API gotchas we hit

Each item is something that happened in our own releases on December 2, 2026. Where a rule comes from documentation or a third party instead, it says so.

| What | What happened | What to do |
|---|---|---|
| Actor description over 300 characters | The create call rejected a 327-character description (limit 300). | Count characters before you push. Keep the shortened text in your source too. |
| `$0` pay-per-event event without a title and description | A `$0` `apify-default-dataset-item` entry without a title and description was rejected. | Leave `apify-default-dataset-item` undefined, or give it a title and description. |
| Input schema property without a `description` | The build failed in about 1 second: `Field schema.properties.<name>.description is required`. The image build never started. | Check every property in `input_schema.json` for `description` before you push. |
| Price change on a public Actor | The API refused a change that took effect immediately. We had to set the start time at least 14 days ahead (we used 14 days plus 1 hour). The change cannot be cancelled and uses a monthly slot for significant pricing changes. | Set prices while the Actor is private. For a public one, plan 14 days ahead. |
| Running a build by ID | `POST .../runs?build=<buildId>` returned 403 `unknown-build-tag`. The Apify reference says `build` takes a tag or a build number. | Run with the tag name. |
| Event counts right after a run | `chargedEventCounts` and the dataset items sometimes read back as 0 just after the run finished, then correct on a later GET. | Read again a few seconds later before you judge a smoke test. |
| Owner runs and events | On our own runs, `chargedEventCounts` was filled in, `accountedChargedEventCounts` was 0 and `eventUsage` was absent. Compute usage was billed. This matches Apify's documentation (owner runs are not billed for events). | Use `chargedEventCounts` to check charging logic. Use `usageTotalUsd` for what the run cost. |
| Cap leaves less than one event | With a $0.01 cap and two files at $0.008 each, our Actor converted the first and skipped the second as `cost_limit` ("the maximum cost per run leaves $0.002"). | Size `maxTotalChargeUsd` for the case you are testing. |
| Reading another key-value store | A run with limited permissions got `ForbiddenError: Insufficient permissions for the key-value store` for a store ID passed as plain text. The same store worked when it was chosen with the input schema's resource picker, and the run's own default store worked. | Use the resource picker, or the run's default store, or a public or signed URL. |
| Public publishes per day | We planned around 5 public publishes per day. That number comes from a third-party note, not from Apify's documentation, and we did not trigger the error ourselves. The API has an error type named `daily-publication-limit-exceeded`. The documentation says that publishing more than 10 Actors needs identity verification. | Treat 5 per day as unconfirmed. Do not queue a sixth publish on the same day without checking the error you get. |

## Calls used by the release checklist

These are the documented endpoints. Check the current reference before relying on them.

- Update tags: `PUT /v2/acts/<id>` with `{"taggedBuilds": {"<tag>": {"buildId": "<id>"}}}`. A tag sits on one build only; a `null` value removes it.
- Upload source to a version with a build tag: `PUT /v2/acts/<id>/versions/<version>`.
- Build: `POST /v2/acts/<id>/builds?version=<version>&tag=<tag>`.
- Capped smoke: `POST /v2/acts/<id>/runs?build=<tag>&memory=256&timeout=180&maxTotalChargeUsd=0.01`.
