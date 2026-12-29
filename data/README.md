# Historical county changes, 1790–1990: the data

License: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Cite as: Joung, Andrew (2026). Historical county changes, 1790–1990, derived from Forstall (1996). https://doi.org/10.5281/zenodo.25313305

## The files

Four tables, each as CSV (`.csv`) and Parquet (`.parquet`) with the same rows and columns.

| Table | One row per | Key |
|---|---|---|
| `county_changes` | event | `event_id` |
| `counties` | county | `county_id` |
| `county_links` | pair of counties and census interval | `county_id_1`, `county_id_2`, `census_before`, `census_after` |
| `county_units` | start census and county | `start_census`, `county_id` |

- `county_changes`: Read what the book says: every county formed, abolished, renamed or changed, with the page and the book's words.
- `counties`: Look up a county's code, its name and the censuses it appears in.
- `county_links`: See which pairs of counties exchanged territory, and in which census interval.
- `county_units`: Build a county panel with fixed boundaries: which counties to add together for a panel that starts at a given census.

## county_changes.csv

| Column | Type | Definition |
|---|---|---|
| `event_id` | string | Event id. An event is one thing the book says about one county. |
| `county_id` | string | County the event is about. Blank if it has no row in `counties`. |
| `partner_id` | string | Other county named in the event. Blank if none, or if it has no row in `counties`. |
| `event_type` | string | Kind of event: birth, abolition, rename, boundary_change, reported_with or other. |
| `partner_role` | string | Other county's part in the event: origin, minor_origin, destination, minor_destination, other_name, reporting_unit or counterpart. |
| `census_before` | integer | Last census before the event. Blank if undated. |
| `census_after` | integer | First census after the event. Blank if undated. |
| `event_year` | integer | Year of the event. Blank unless the book prints one. |
| `pdf_page` | integer | Page of the scanned book. The printed page number is this minus 11. |
| `quote` | string | The book's words. |
| `flagged` | integer | 1 if the model that read the book doubted the row, or the author ruled on it, else 0. |

## counties.csv

| Column | Type | Definition |
|---|---|---|
| `county_id` | string | County id: state, kind of area and name, as in `ga-county-fulton`. |
| `name` | string | Name as the book prints it. |
| `state_abbr` | string | State's two-letter postal abbreviation. |
| `unit` | string | Kind of area: county, parish, borough, city or subdivision. |
| `fips` | string | Standard five-digit code. Blank if the county has none. |
| `fips_source` | string | Where `fips` comes from: census_1990 (a county of the 1990 census) or book (a county that ended before 1990). Blank if `fips` is blank. |
| `first_census` | integer | First census in which the county appears. |
| `last_census` | integer | Last census in which the county appears. |
| `present` | string | Every census in which the county appears, separated by spaces. |

## county_links.csv

| Column | Type | Definition |
|---|---|---|
| `county_id_1` | string | First county of the pair. |
| `county_id_2` | string | Second county of the pair. |
| `census_before` | integer | Last census before the change. Blank if undated. |
| `census_after` | integer | First census after the change. Blank if undated. |
| `birth` | integer | 1 if one county was formed from the other, else 0. |
| `abolition` | integer | 1 if one county was abolished into the other, else 0. |
| `reported_with` | integer | 1 if the census reported the two counties as one figure, else 0. |
| `boundary_change` | integer | 1 if the book records a boundary change between the two, else 0. |
| `small_part` | integer | 1 if the book says only a small part moved, else 0. |
| `pools_through` | integer | Last start census for which the two counties are added together. |
| `event_ids` | string | Ids of the events behind the link, separated by spaces. |

## county_units.csv

| Column | Type | Definition |
|---|---|---|
| `start_census` | integer | First census of the panel: 1790, 1800 and so on to 1980. |
| `county_id` | string | County id. |
| `fips` | string | County's standard five-digit code. Blank if it has none. |
| `unit_id` | string | Unit of the county for this start census. Counties with the same `unit_id` are added together. |
| `unit_size` | integer | Number of counties in the unit. |

## How the units are built

1. Every event that ties two counties together makes a link, dated by its census interval: one county formed from the other, one abolished into the other, a boundary change, or one census figure for both.
2. For a panel that starts at a given census, a link pools its two counties when the change came after that start, or when that census itself gave one figure for both.
3. Counties joined by pooling links, directly or through other counties, form one unit.

Example: Fulton County, Georgia, took in Campbell and Milton in 1932. For a start census of 1930 or earlier the three are one unit. From 1940 on, Fulton stands alone.

To use the units, keep the rows of your start census, merge them to your data on `fips`, and add up within `unit_id`. A panel that ends before 1990 can use the same units, or finer ones from the script's option `--end-census`. The units do not treat Alaska, New York City or Virginia's independent cities specially, and the script has an option for each.
