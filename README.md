# Spatial reach of top-3 rankings on Google Maps in 50 UK towns

**teho Research 004 · Dataset version 1.0.0 · 11 December 2026**

Jonas Przysucha ([ORCID 0009-0004-1115-2082](https://orcid.org/0009-0004-1115-2082)), Teho Studio, Berlin

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25092780.svg)](https://doi.org/10.5281/zenodo.25092780)

DOI for all versions: [10.5281/zenodo.25092780](https://doi.org/10.5281/zenodo.25092780) · this version (1.0.0): [10.5281/zenodo.25092781](https://doi.org/10.5281/zenodo.25092781)

Study: [teho-studio.com/en/research/google-maps-top-3-reach](https://teho-studio.com/en/research/google-maps-top-3-reach) · German version: [teho-studio.de/studien/google-maps-top-3-reichweite](https://teho-studio.de/studien/google-maps-top-3-reichweite)

## Abstract

Local businesses commonly check their Google Maps ranking with a single search from their own premises. Google Maps, however, ranks businesses relative to the searcher's location. This dataset measures how far a top-3 position at a town centre carries across the town. On Thursday 26 November 2026, between 12:06 and 12:13 UK time, 13,750 Google Maps searches were run in 50 randomly drawn UK towns from 25 locations per town, arranged in a 5 × 5 grid with 1.5 km spacing. For the 568 businesses in the top 3 at the town centre for one of four trades (restaurants, beauty salons, dentists, plumbers), the dataset gives the share of locations 1.5 km and 3 km from the centre at which the business is still in the top 3. A restaurant in the top 3 at the centre is in the top 3 at 5 % [95 % CI 3 to 7] of the locations 3 km away; plumbers carry furthest, at 16 % [12 to 19].

## 1. Background

Google states that local results are ranked by relevance, distance and prominence ([Google Business Profile Help, answer 7091](https://support.google.com/business/answer/7091)). Distance is measured from the searcher, so the same search returns different businesses at different points of a town. The size of this effect at town scale, and how it differs between trades, has not been reported for a random sample of towns. This dataset provides that measurement for the United Kingdom.

## 2. Methods

### 2.1 Sampling of towns

- **Frame:** all places tagged `city` or `town` in OpenStreetMap within the United Kingdom with at least 10,000 inhabitants (909 places). Population from OpenStreetMap, otherwise from the place's Wikidata entry. About 130 towns with a population in neither source are not in the frame. Central London is excluded because it has no single centre; outer London towns are included.
- **Draw:** stratified random sample with a fixed seed (20261122): 10 of the 55 places with 150,000 inhabitants or more, 20 of the 297 with 30,000 to 149,999, and 20 of the 557 with 10,000 to 29,999. The sample holds 41 towns in England and 3 each in Scotland, Wales and Northern Ireland, with 10,216 to 766,399 inhabitants.
- **Check:** a town is kept when at least a quarter of its restaurant results carry the town's name in the address. All 50 towns passed; none was replaced.

### 2.2 Search grid

The centre of a town is its OpenStreetMap place point. Around it lie 25 search points in a 5 × 5 grid with 1.5 km spacing, spanning 6 km × 6 km. The inner ring holds 8 points 1.5 km from the centre (2.1 km at the corners), the outer ring 16 points 3 km from the centre (up to 4.2 km at the corners). The spacing was set by a rule fixed before the pilot of 25 November 2026: the pilot's 1 km grid was widened because the centre's top 3 still held more than half of the outer points.

### 2.3 Data collection

- **Source:** Google Maps results retrieved through the DataForSEO Google Maps SERP API (standard queue), language English, zoom 14, the search point given as coordinates, up to 20 results per search.
- **Terms:** per trade the trade term (`restaurant`, `beauty salon`, `dentist`, `plumber`) and one or two narrower terms; 11 terms in total. This dataset covers the four trade terms (5,000 searches); the narrower terms enter the category analysis on the study page.
- **Time:** Thursday 26 November 2026. Posted 12:05 to 12:12 UK time and carried out by the provider between 12:06 and 12:13 (its timestamp of each search). A search counted only if carried out between 12:00 and 14:00 UK time; all 13,750 were.
- **Empty searches:** at 305 of the 13,750 searches Google listed no business. They count as searches in which no business is in the top 3. They are mostly searches for cosmetic and emergency dentists in small towns.

### 2.4 Units and inclusion

- **Unit:** a business listed by Google Maps, identified by its Google place identifier.
- **Included:** the businesses in positions 1 to 3 at the centre point for the trade term, three per town and trade.
- **Excluded:** service-area businesses that hide their address. Their coordinates in the data are a placeholder, not their location, so a distance cannot be computed. This removes 32 plumbers (one town has no plumber left) and none of the other trades.

### 2.5 Variables

For each included business, every grid point is classified as top 3 (the business is in positions 1 to 3 of the search for its trade term at that point) or not. The shares at 1.5 km and 3 km are the proportions of the 8 inner-ring and the 16 outer-ring points that are top 3. Review counts are as shown in the search result at the centre point. Review groups are terciles of the review count within each trade: `fewest` below the value at rank n/3, `middle` below the value at rank 2n/3, `most` at or above it; ties make the groups unequal by one or two businesses.

### 2.6 Analysis

Reach is the mean of the per-business shares within a trade. Confidence intervals are 95 % percentile intervals from a cluster bootstrap that resamples whole towns (2,000 draws, seed 20261122), because the businesses of one town compete for the same three positions and are not independent. No correction for multiple comparisons is applied; the tables describe, they do not test.

## 3. Data records

| File | Content |
|---|---|
| `data/google-maps-top-3-uk.csv` | 568 rows, one per included business. UTF-8, comma-separated, header row, no missing values. |
| `datapackage.json` | Machine-readable description of the file ([Frictionless Data](https://specs.frictionlessdata.io/) Data Package with Table Schema). |
| `analysis/reproduce.py` | Reproduces Tables 1 and 2 including intervals. Python 3.8 or later, standard library only. |
| `analysis/expected_output.txt` | Output of the script for this version. |
| `SHA256SUMS` | Checksums of the data file and the expected output. |

### Codebook: `data/google-maps-top-3-uk.csv`

| Column | Type | Values | Description |
|---|---|---|---|
| `town` | integer | 1 to 50 | Town identifier. Numbers are assigned in the order of the towns' OpenStreetMap identifiers; the key to town names is not published (see section 6). |
| `trade` | string | `restaurant`, `beauty_salon`, `dentist`, `plumber` | Trade, equal to the search term. |
| `reviews` | integer | 0 to 4,607 | Number of Google reviews shown in the centre search result; 0 also where no count was shown. |
| `review_group` | string | `fewest`, `middle`, `most` | Tercile of `reviews` within the trade (section 2.5). |
| `share_top3_1_5km` | number | 0 to 1 | Share of the 8 inner-ring points (1.5 km) at which the business is in the top 3. |
| `share_top3_3km` | number | 0 to 1 | Share of the 16 outer-ring points (3 km) at which the business is in the top 3. |
| `points_top3_of_25` | integer | 1 to 25 | Number of all 25 grid points, centre included, at which the business is in the top 3. |

## 4. Results

**Table 1.** Reach of the businesses in the top 3 at the town centre. Means with 95 % town-bootstrap intervals.

| Trade | Businesses (towns) | Top 3 at 1.5 km | Top 3 at 3 km | Median points of 25 |
|---|---|---|---|---|
| Restaurants | 150 (50) | 20 % [14 to 26] | 5 % [3 to 7] | 1 |
| Beauty salons | 150 (50) | 11 % [7 to 15] | 2 % [1 to 3] | 1 |
| Dentists | 150 (50) | 41 % [34 to 50] | 8 % [6 to 11] | 4 |
| Plumbers | 118 (49) | 35 % [29 to 41] | 16 % [12 to 19] | 6 |

**Table 2.** Top 3 at 3 km by tercile of review count within the trade.

| Trade | Fewest reviews | Middle | Most reviews |
|---|---|---|---|
| Restaurants | 6 % [4 to 9] | 4 % [2 to 7] | 4 % [2 to 7] |
| Beauty salons | 0 % [0 to 0] | 3 % [2 to 5] | 3 % [1 to 5] |
| Dentists | 8 % [4 to 11] | 7 % [5 to 10] | 10 % [7 to 13] |
| Plumbers | 4 % [1 to 8] | 17 % [12 to 23] | 25 % [20 to 31] |

## 5. Technical validation

- **Queue against live results:** in a pilot on 25 November 2026 (5 other towns, 1,500 searches), the top 3 from the standard queue agreed with live searches from the same points at 0.98, against 0.95 for two live searches of each other (50 pairs). The queue therefore does not return a different ranking.
- **Completeness:** all 13,750 searches returned and were carried out inside the time window. In the pilot, stored results matched the raw answers in 1,500 of 1,500 searches.
- **Software:** the collection and analysis pipeline carries 376 automated tests, including synthetic grids with planted effects that must be recovered and null effects that must not be.
- **Single collection:** a grid point with a task identifier is never requested twice, and a round is collected on one day.
- **Reproduction:** `analysis/reproduce.py` reproduces the stored results of the original analysis from this file to the last digit (see section 9 for one correction to the published page).

## 6. Usage notes and limitations

1. **One time point.** One Thursday lunchtime. Whether a business is open affects its position; at that time 75 % of restaurants and 95 to 100 % of salons, dentists and plumbers were open. Evenings and weekends may differ.
2. **Selection on the outcome.** Businesses enter because they are in the top 3 at the centre on this day. Some are there by chance, which lowers measured reach relative to typical reach (regression to the mean). A repeat in 10 towns one week later found 4 to 11 % of top-3 places held by another business.
3. **Review groups are small** (39 to 51 businesses), so their intervals are wide.
4. **Association only.** The review-count comparison shows co-occurrence, not effect.
5. **Generalisation.** The figures describe these 50 towns and four trades on this day.
6. **Anonymity.** Sole traders are natural persons, so their business listings can be personal data under UK GDPR. Business names, place identifiers, addresses, coordinates and the town key are therefore withheld. Do not attempt to re-identify businesses.

## 7. Data availability

This file is the complete data behind Tables 1 and 2. The raw search results are not shared: they name businesses, and redistribution of the provider's raw data is not covered by its terms.

## 8. Competing interests, funding and ethics

- **Competing interests:** Teho Studio optimises Google Business Profiles and builds websites for a living.
- **Funding:** none from outside Teho Studio.
- **Ethics:** no human participants; no personal data is published.

## 9. Versions

See [CHANGELOG.md](CHANGELOG.md). Version 1.0.0 corrects two figures of the study page as first published on 8 December 2026.

## 10. Licence and citation

Data and documentation: [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0). Code in `analysis/`: [MIT](LICENSE-CODE).

Please cite as:

> Przysucha, J. (2026). *Spatial reach of top-3 rankings on Google Maps in 50 UK towns* (teho Research 004, Version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25092781

Machine-readable citation: [CITATION.cff](CITATION.cff).

## Contact

Teho Studio, Berlin · info@teho-studio.com
