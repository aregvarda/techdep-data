# TechDep (Technology Dependency Atlas) · version 71

Areg Vardanian · 27 December 2026 · https://techdep.org/database
Dataset license CC BY 4.0. See LICENSE.md for attribution and limits on third-party material.

The ten techdep-*.csv tables describe the same 8,631 directed records in different languages. Join by record_id. Counting translations as separate records inflates totals. The data cover selected examples. A link alone does not establish dependence.

## Repository files

The repository includes the English table and its supporting tables. Download [all ten languages](https://techdep.org/data/v71/TechDep-v71.zip) for the full release. For the [current English CSV](https://techdep.org/data/latest/techdep-en.csv) follow redirects. Cite a version when reproducing a result. Selected past versions are in the [Zenodo archive](https://doi.org/10.5281/zenodo.25400119).

In this directory run `python3 verify.py` to validate the English files. The archive has a separate checker linked below. See [field definitions](codebook.md), release.json and counts.json. research.csv lists sources for each article–record pair. observations.csv is a legacy supplement to earlier briefs. It is not a complete table of current measurements.

## Corrections

No new record IDs. The 2,726 profile pages include additional public bodies. Use profiles.csv to map the 3,217 entities to public pages. The links resolve to the live website. Citation metadata and SHA256SUMS describe this fixed release. The archive is https://techdep.org/data/v71/TechDep-v71.zip and its checker is https://techdep.org/data/v71/verify.py. Keep the two files together and run python3 verify.py.

The EU file now contains 2,460 records. It restores 412 records missing from the separate export in release 70. This is a coverage correction, not a change in Europe’s technology position. Split provider_countries and recipient_countries on |. Any EU or member country code qualifies. A party combining EU and non-EU codes makes the link mixed. Classify the remainder as internal, inward or outward from the EU perspective. Sector selections overlap. sector-membership.csv gives the complete mapping. sector-rules.json describes the product rules and prior curated selections. Each individual sector CSV is available at https://techdep.org/data/v71/sector/{sector}-{language}.csv.

Article datasets remain tied to their historical releases. The attached article-records.csv maps 129 pairs across 17 articles and 127 records. Use it for all matches. research_url contains a single link for compatibility. Additional translations of older article excerpts reproduce their original fields where possible and use the localised descriptions from this release.

## Evidence

changes-v71.csv lists ten records with subsequent evidence or corrected event classification. The source and published fields identify the original document. Use period_note and period_sources for subsequent evidence. An observation can have month precision. A missing observation means the date is unknown. A launch is a historical event. A procurement award alone does not establish usage or expenditure. Contract ceilings, grants, loans and payments must be distinguished. A published offer does not prove a continuing service.

review-queue.csv contains 581 records with no completed dated check. follow-up.csv lists 900 records still requiring manual review, including the 581. The screen on 27 December used public excerpts and case-insensitive name matching. both_names_in_excerpt requires both names of at least three normalized characters. excerpt_only indicates a text extract without that match. unresolved indicates no usable extract. alternate_official_page indicates a separate official release. This check does not verify claims or date of service. It never advances checked. An unresolved link may still work in a browser. Don't infer failure from missing evidence. Read the underlying source before interpreting a record.
