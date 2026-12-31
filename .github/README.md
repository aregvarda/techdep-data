# TechDep (Technology Dependency Atlas)

Areg Vardanian · Version 72 · 31 December 2026 · [Explore TechDep](https://techdep.org/database)

TechDep documents ownership, financing, procurement and supply relationships between technology companies, products and public institutions. A citation accompanies each record. The selection reflects publicly available evidence. A recorded relationship alone does not establish dependence.

## What changed in v72

This edition retains all 8,631 directed records in v71.3 and adds **64 records**. The 8,695 records cover 3,323 entities across 2,794 public profiles and cite 4,619 distinct primary URLs. The EU extract includes 2,507 records.

- [All ten languages and supporting files](https://techdep.org/data/v72/TechDep-v72.zip)
- [English CSV for v72](https://techdep.org/data/v72/techdep-en.csv) · [Latest English CSV](https://techdep.org/data/latest/techdep-en.csv)
- [Archive checker](https://techdep.org/data/trace-v72/verify.py) · [Field definitions](https://github.com/aregvarda/techdep-data/blob/main/codebook.md)
- [Methodology](https://techdep.org/methodology) · [Evidence and history](https://techdep.org/transparency) · [Research briefs](https://techdep.org/research)

## Using this release

Run `python3 verify.py` in the repository root to verify the English files. To check the multilingual archive, download its separate checker into a directory with the ZIP and run it there. Translations share the same record IDs. Join on record_id to avoid counting the same record repeatedly.

Use profiles.csv to resolve provider_id and recipient_id to public pages. Several public bodies may share a jurisdiction profile. The published field dates the source. It may differ from when the relationship began. An award alone establishes neither delivery nor continuing use. Interpret announcements, historical events and active relationships separately.

The origins and evidence tables document release history and citation access. The 638 comparisons in comparisons.csv are historical checks from v71.3, covering 493 documents. Three contract questions remain open. The separate source-review.csv retains the earlier review. The changes-v71.csv, review-queue.csv and follow-up.csv files describe v71 and should be used only for historical comparisons. Their historical counts do not measure outstanding work in v72.

For EU selections, split each endpoint's country codes at the vertical bar. Include rows with EU or a member country at either end. Mixed affiliations combine EU and non-EU codes on the same side. The remaining records are internal, inward or outward from the EU perspective. Sector selections may overlap. See sector-membership.csv and sector-rules.json.

Research datasets retain the release used by their authors. The article-records.csv and research.csv files map 129 article–record pairs across 17 briefs. The observations.csv supplement covers selected earlier briefs. The [v71.3 country extracts](https://github.com/aregvarda/techdep-data/tree/main/country-extracts-v71.3) remain available under their original version.

## Cite the data

Vardanian, A. (2026). *TechDep (Technology Dependency Atlas)*, version 72. [Dataset](https://techdep.org/data/v72/TechDep-v72.zip). CC BY 4.0. See LICENSE.md for attribution and limits on third-party material.

[Archived versions on Zenodo](https://doi.org/10.5281/zenodo.25400119) · [GitHub releases](https://github.com/aregvarda/techdep-data/releases)
