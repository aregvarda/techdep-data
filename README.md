# TechDep Technology Dependency Database · v28

Areg Vardanian · 19 December 2026 · [Website](https://techdep.org) · [Methods](https://techdep.org/methodology) · [EU network](https://techdep.org/eu)

## Reproduce the release

Run `python3 verify.py` in this directory using Python 3.8 or later. This checks IDs and joins and reproduces the coverage and selected article calculations offline. It cannot verify current operations or substitute for reading the sources.

- **techdep-en.csv** contains one row per documented claim between two profiles. Multiple rows can describe one transaction. Other languages share the same record IDs. Never combine languages to count relationships.
- **research.csv** gives the relationships used by the five briefs. Join by record_id to **observations.csv** for article measurements. Version 2.3.3 dates one connector release. The US$200m equity proposal is included in the US$600m package. A warrant ceiling is a conditional right. The Childress MW values refer to the same campus. Usage ratios are aggregate comparisons across firms from OpenAI's own analysis. TD-0001 links the product to its developer and supplies context only. Each metric has its own source. Firm identities and productivity changes cannot be inferred.
- **eu.csv** counts each relationship once using the 27 member countries at publication plus code EU for supranational actors. Provider geography outside and recipient inside gives inward, the reverse gives outward. Internal requires both sides wholly in scope. Mixed or missing geography stays separate. Counts measure coverage, including regulation, historical events and plans. They are unsuitable as dependence scores.
- **review-queue.csv** contains all rows with an empty checked field. Active labels in this file are historical classifications pending review. Restricting to dated checks still requires reading the cited passage and consulting later evidence for a current claim.

## Reading the fields

Use record_id as a join key, with provider_id and recipient_id for stable endpoints. Direction expresses the stated role. For public awards the authority points to the recipient. For multi-party agreements several participants may refer to a single instrument. Published dates belong to sources. Observation dates record the dated event or report, including notification dates. Start and end require independent temporal evidence. Dates may be precise to the year or month only. Scheduled fields are forecasts. Blank cells mean unknown or inapplicable.

Status codes distinguish active as reported, ended, planned, event, documented observation and source only. The checked field dates an editorial review step, with access indicating what was available. A checked entry can rely on a registry or excerpt. Review_attempt includes machine searches. Machine_match records both names in a line (pair), across text (page), one name (partial), neither name (unresolved), or unavailable text. Machine_date_match compares date strings. These lexical tests use aliases and can produce false positives. They do not determine factual reliability. Status_review marks new observations or legacy active records awaiting review. Missing values may predate this field. See the online codebook for the remaining columns.

## Cite

Vardanian, A. (2026). *TechDep Technology Dependency Database* (v28) [Data set]. TechDep. https://techdep.org/data/v28/techdep-en.csv

Use CITATION.cff or techdep.bib. See LICENSE.md for attribution and third-party exclusions. SHA256SUMS covers this release.
