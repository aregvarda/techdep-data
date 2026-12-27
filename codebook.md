# TechDep v71 field definitions

**record_id** — One ID per directed relationship. Blank values indicate missing or inapplicable information.

**provider recipient direction** — The arrow runs from provider to recipient. In a profile export, direction is relative to that profile.

**provider_type recipient_type provider_countries recipient_countries** — Profile types and country codes. A vertical bar separates multiple codes. Public bodies are grouped by jurisdiction. A flag alone cannot establish state control or the location of a server.

**category relationship description** — Broad category, specific label and description in the selected language.

**public_group public_mechanism** — Public sector group and specific instrument. The groups cover capital, purchasing, rules and cooperation.

**publisher published source period_sources period_note** — Main citation and its publication date. Supplementary URLs and notes qualify the timing.

**observation date_basis start_year start_date end_year end_date purchases_end support_end** — Observation, period limits and the basis for dating. Purchases and support can end on different dates.

**audit access checked date_check review_pass previous_date previous_source** — Review method, access, date checks, review round and prior citation where retained.

**status** — Current evidence, a documented end, a plan, a dated event, an observation or a source with no established activity date.

**provider_id recipient_id** — Stable endpoint keys. Join each to entity_id in profiles.csv. A parent profile can contain several public bodies.

**research_url** — A direct article reference when present. Use research.csv for complete coverage of all 17 briefs.

**review_attempt machine_match machine_date_match status_review** — Attempt date, automated matches and review flag. A name match alone cannot establish an active relationship.

**scheduled_start scheduled_end** — Announced timing. These dates do not establish that delivery took place.

**warrant_max_shares initial_strike_usd exercise_term_years** — Contract terms for individual warrant tranches. The maximum is conditional and is not an observed shareholding.

## Categories and status counts

- Corporate — 1269
- Infrastructure — 3010
- Data — 197
- Services — 2308
- Public sector — 1847
- active — 426
- event — 2808
- planned — 650
- documented — 4636
- ended — 95
- source — 16

See README.md for source checks, screening, historical observations, sector and EU selection rules.
