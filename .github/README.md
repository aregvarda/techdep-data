# [TechDep (Technology Dependency Atlas)](https://techdep.org/)

Who owns a technology provider? Which firms supply a product, and which public institutions have invested in it? TechDep connects each recorded relationship to its source. You can [search the database](https://techdep.org/database), [read the methodology](https://techdep.org/methodology) or explore [research briefs](https://techdep.org/research).

## Version 51 · 25 December 2026

[Download the research archive (ZIP, 5.88 MB)](https://zenodo.org/records/25615488/files/TechDep-v51-research.zip?download=1) · [Zenodo record](https://doi.org/10.5281/zenodo.25615488) · [All archived versions](https://doi.org/10.5281/zenodo.25400119)

The archive contains 7,134 directed records across 2,258 public profiles and 3,695 distinct main source URLs. A dated evidence check is available for 6,553 records. The database covers selected cases. An observed link alone cannot establish dependence on a supplier.

1. Extract the ZIP and run `python3 verify.py` with Python 3.8 or later. This checks file hashes, identifiers, profile joins and totals offline.
2. Start with `techdep-en.csv` or one of the nine other language files. They cover the same records. Join by `record_id` to compare wording across languages.
3. Match `provider_id` and `recipient_id` separately to `entity_id` in `profiles.csv`. Check the status before counting an announcement or historical event as a current relationship. Field definitions are in `codebook.md`.

## Cite the data

Vardanian, A. (2026). *TechDep (Technology Dependency Atlas)* (Version 51) [Data set]. Zenodo. [https://doi.org/10.5281/zenodo.25615488](https://doi.org/10.5281/zenodo.25615488)

Use the citation files inside the downloaded archive for version 51. The data and original documentation are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See LICENSE.md for attribution and third-party rights.

## Earlier releases

The files in the repository root, including the GitHub citation file and checksums, reproduce [version 44](https://doi.org/10.5281/zenodo.25464462) with 5,372 records. Its [replication instructions](https://github.com/aregvarda/techdep-data/blob/main/README.md) remain available. The [first archived version, 28](https://doi.org/10.5281/zenodo.25400120), has its own DOI.

[Areg Vardanian](https://aregvardanian.com/#techdep) · [ORCID](https://orcid.org/0009-0004-3479-6358)
