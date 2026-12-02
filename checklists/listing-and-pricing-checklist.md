# Listing and pricing checklist

## Listing

- [ ] Title and description say what the Actor does and what it does not do.
- [ ] Description is 300 characters or fewer (a 327-character description was rejected by the create call).
- [ ] Every input-schema property has a `description`. A property without one fails the build before the image starts.
- [ ] Default input (the `prefill`/default values) runs successfully and cheaply. A first-time user will press Start without changing anything.
- [ ] README states limits and refusals plainly.
- [ ] Anything that is not yours to claim (a trademark, a site you scrape, data you do not own) has the right "not affiliated" or credit line.
- [ ] Check Apify's Store publishing terms before you add any link or promotion to an Actor README or description. The terms restrict promoting products or services outside the platform.
- [ ] No personal names, private paths, internal notes or access tokens in the README or the uploaded source.

## Pay-per-event prices

- [ ] Run each priced case first (see `COSTS.md`) and read the platform usage. Do not price from a guess.
- [ ] Decide your own rule for price versus compute and write it down. (We used a rule of thumb that a typical run's compute should stay well under the event price. That is a choice, not a platform rule.)
- [ ] Check the longest or slowest allowed input, not only the demo input. In our data a 60 second conversion cost about 9 to 14 times what a 5 second one did.
- [ ] Set prices while the Actor is still private if you can. Prices on a public Actor need advance notice.
- [ ] A `$0` event such as `apify-default-dataset-item` needs a title and a description, or leave it undefined. A bare `$0` entry was rejected by the API.
- [ ] Each event has a title and a description a user can understand.
- [ ] The README price lines are copied from the live prices, not typed from memory.

## After publishing

- [ ] Read the public Store page again and compare the price wording.
- [ ] Keep a rollback build tag in case a user-facing problem shows up.
