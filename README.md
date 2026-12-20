# TechDep Technology Dependency Database, version 44

Areg Vardanian, published on techdep.org on 20 December 2026.
Cite this specific release at https://doi.org/10.5281/zenodo.25464462.
The series DOI https://doi.org/10.5281/zenodo.25400119 resolves to the latest version.

## Reproduce the results

Extract the ZIP, change into TechDep-v44 and run `python3 verify.py` with Python 3.8 or newer. No packages or network access are required. The script checks the file digests, verifies record IDs and subsets, recomputes coverage from the English CSV and reproduces selected calculations. It cannot verify current source availability or the truth of claims.

## Files and interpretation

- techdep-en.csv contains 5,372 directed relationship records. A row is evidence for one specific claim. A plan or a past event does not imply an active dependency today. The sample is purposive and coverage differs by sector and country. Empty fields can mean unknown or inapplicable.
- profiles.csv maps the 1,131 underlying entity IDs to 1,098 public profile IDs and URLs. The 33 nested public bodies remain separate in the source records.
- codebook.md describes the main fields. counts.json gives expected totals for this release. Distinct source counts use exact main URLs. A check date records a review at a particular time.
- review-queue.csv lists all 581 records without a check date. Machine matches are not verification. The 270 active claims without dated checks require further review.
- eu.csv contains all non-outside rows under the EU rule in verify.py. EU includes the 27 member states and the EU itself. Mixed or missing geography is labelled mixed and is reported separately. This group alone cannot establish EU exposure.
- research.csv is a many-to-many crosswalk of 55 links to 10 research briefs. It includes the three additional briefs without a dedicated research_url in the master CSV. Join on record_id. observations.csv contains the numerical inputs for selected calculations from five briefs. The selected examples do not reproduce every conclusion of the articles.
- CITATION.cff and techdep.bib identify this version. LICENSE.md describes attribution and third-party rights. SHA256SUMS covers all files except itself.

See https://techdep.org/methodology for selection and verification procedures. Cite primary sources when using individual claims.
