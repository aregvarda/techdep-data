# TechDep (Technology Dependency Atlas) · Country extracts

These five extracts of [release 71.3](https://techdep.org/data/v71.3/TechDep-v71.3.zip) (28 December 2026) make the records for a particular country easier to inspect. The Swiss files contain the same 98 records in two languages. Each file has 26 columns, a header, comma separators and UTF-8 encoding. The language refers to the descriptions. Stable identifiers, field names and status codes are shared across languages.

| Country | Code | CSV | Records | Distinct source URLs |
|---|---|---|---:|---:|
| Portugal | PT | [Português](techdep-pt-pt-v71.3.csv) | 22 | 20 |
| Sweden | SE | [Svenska](techdep-se-sv-v71.3.csv) | 247 | 154 |
| Finland | FI | [English](techdep-fi-en-v71.3.csv) | 169 | 96 |
| Austria | AT | [Deutsch](techdep-at-de-v71.3.csv) | 56 | 35 |
| Switzerland | CH | [Deutsch](techdep-ch-de-v71.3.csv) · [Français](techdep-ch-fr-v71.3.csv) | 98 | 63 |

## How to reproduce a selection

Start with the appropriate language CSV in the release archive. Split the values of `provider_countries` and `recipient_countries` at each vertical bar. Keep a row once if either list contains the exact country code. Retain the 26 fields in the order given by the header of the extract. No field values have been changed.

A country code describes an affiliation of an entity. It does not locate a transaction. The same record can appear in more than one country extract. To combine files, join or deduplicate by `record_id`. For example, TD-4985 appears in the Swedish and Swiss selections because it links Ericsson and Swisscom.

## Reading a record

- **Participants.** Use `provider_id` and `recipient_id` to identify the two endpoints. The corresponding names, types and country codes describe them. Read the direction together with `relationship`, `category` and `description`.
- **Evidence.** Follow the URL in `source` to check the document. `publisher` and `published` refer to that source. `checked` records the last comparison date in the release, which can include an automated check.
- **Status and dates.** The field `status` distinguishes a reported relationship (`documented`), event (`event`), plan (`planned`), current relationship at the time of the release (`active`) or ended relationship (`ended`). An announcement alone does not establish implementation. The start and end fields, `date_basis`, `period_note` and `period_sources` record available timing evidence.
- **Public sector.** The optional `public_group` and `public_mechanism` fields classify public-sector roles. Blank fields can be inapplicable or unknown. Coverage depends on public disclosure and source selection. A missing row does not establish the absence of a relationship.

[Methodology](https://techdep.org/methodology) · [Project website](https://techdep.org/) · [Release series](https://doi.org/10.5281/zenodo.25400119)

## Country notes

**Portugal.** As 22 relações incluem a notificação da Chave Móvel Digital e os acordos anunciados pela Nokia e pela NOS para a rede 5G. Cada linha remete para a respetiva fonte. O código PT identifica a ligação de pelo menos uma das partes a Portugal.

**Sverige.** De 247 posterna omfattar bland annat Ericssons leveranser och Sveriges medverkan i konsortiet för superdatorn LUMI. Varje post har en källhänvisning. Landskoden SE gäller minst en av parterna och anger inte var en affär ägde rum.

**Suomi.** Aineiston 169 tietuetta käsittelevät muun muassa Nokian verkkotekniikkaa ja CSC:n ylläpitämää LUMI-supertietokonetta. Jokaisessa tietueessa on linkki lähteeseen. Maakoodi FI kertoo vähintään yhden osapuolen yhteydestä Suomeen. CSV-tiedoston kuvaukset ovat englanniksi.

**Österreich.** Die 56 Einträge umfassen unter anderem ID Austria und die österreichische Beteiligung an EuroHPC. Jede Zeile verweist auf eine Quelle. Der Ländercode AT bezieht sich auf mindestens eine beteiligte Partei und sagt nichts über den Ort des Vorgangs aus.

**Schweiz / Suisse.** Die 98 Einträge umfassen unter anderem die Hardware des Supercomputers Alps und die Zusammenarbeit zwischen Swisscom und Ericsson. Beide Sprachfassungen haben dieselben Kennungen. Les 98 fiches couvrent notamment les composants du supercalculateur Alps et la collaboration entre Swisscom et Ericsson. Les identifiants sont identiques dans les deux versions linguistiques.

## Attribution and reuse

Areg Vardanian (2026). *TechDep (Technology Dependency Atlas)*, version 71.3, country extracts prepared on 30 December 2026.

© 2026 Areg Vardanian. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) covers the original database selection, arrangement, descriptions and documentation. Credit the author and project, link the release and licence, and identify any changes. Rights in linked third-party materials, marks, logos and source titles remain with their holders. No endorsement is implied.
