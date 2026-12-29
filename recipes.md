# Recipes for Historical county changes, 1790–1990

Nine short programs: three jobs, each in Python, R and Stata. Each program runs as printed and reads from https://andrewjoung.com/county-changes/. The section The rules in full, at the end, gives the rules behind them. The [data dictionary](data/README.md) defines every column.

The main job is to map a county panel to units: give every county of a panel its unit for a start census, then add up within the unit. A count adds up. A rate or a mean is rebuilt from its summed numerator and denominator. In the example, Fulton County, Georgia, absorbed Campbell and Milton in 1932. For a 1920 start the three are one unit, `13121`, so the unit's total of 1920 compares with its total of 1940. Each recipe for that job prints two rows: unit `13121` with 130 in 1920 and 150 in 1940.

A loading recipe prints `01003`, the code of Baldwin County, Alabama, and `3750 links`. A history recipe prints `6 events` and `4 links` for Fulton County, Georgia.

## Python

The Python recipes use pandas 2 or later with pyarrow. The Parquet files carry the types.

### Load a table with the right types (Python)

```python
import pandas as pd

BASE = "https://andrewjoung.com/county-changes"

# The Parquet files carry the types: a code is text, a year or a count is a
# whole number that can be missing.
counties = pd.read_parquet(f"{BASE}/data/counties.parquet")
print(counties.dtypes)
print(counties.loc[counties["county_id"] == "al-county-baldwin", "fips"].item())

# A CSV file carries no types. Read every column as text, so that no code
# loses its leading zero, then convert the number columns in use.
links = pd.read_csv(
    f"{BASE}/data/county_links.csv", dtype=str, keep_default_na=False, na_values=[""]
)
links["census_after"] = pd.to_numeric(links["census_after"]).astype("Int64")
print(len(links), "links")
```

### Map a county panel to units (Python)

```python
import pandas as pd

BASE = "https://andrewjoung.com/county-changes"
START = 1920  # the last start census at or before the panel's first year

# A panel with a five-character text code, one row per county and year.
# For a numeric code:
# panel["fips"] = panel["fips"].astype(int).astype(str).str.zfill(5)
panel = pd.DataFrame(
    {
        "fips": ["13121", "13041", "13203", "13121"],
        "year": [1920, 1920, 1920, 1940],
        "value": [100, 20, 10, 150],
    }
)

units = pd.read_parquet(f"{BASE}/data/county_units.parquet")
units = units.loc[units["start_census"] == START, ["fips", "unit_id"]].dropna()
panel = panel.merge(units, on="fips", how="left", validate="many_to_one")
# A code that finds no unit: the county ended before the start census,
# or the code is no standard code. Look the county up in counties.
assert panel["unit_id"].notna().all(), panel[panel["unit_id"].isna()]
# A total is right only where the panel has a value for every member of the
# unit that exists in that year. A missing value must not count as zero.
assert panel["value"].notna().all()
by_unit = panel.groupby(["unit_id", "year"], as_index=False)["value"].sum()
print(by_unit)
```

### Pull one county's history (Python)

```python
import pandas as pd

BASE = "https://andrewjoung.com/county-changes"

# Find the id. A name can repeat within a state, so check `unit` as well.
counties = pd.read_parquet(f"{BASE}/data/counties.parquet")
found = counties[(counties["state_abbr"] == "GA") & (counties["name"] == "Fulton")]
county_id = found["county_id"].item()  # ga-county-fulton

# Every event about the county, from its own side and from its partners'.
changes = pd.read_parquet(f"{BASE}/data/county_changes.parquet")
about = (changes["county_id"] == county_id) | (changes["partner_id"] == county_id)
history = changes[about].sort_values(["census_after", "event_id"])
columns = ["census_before", "census_after", "event_year", "event_type"]
print(history[columns + ["county_id", "partner_id", "quote"]].to_string())
print(len(history), "events")

# The same changes, each counted one time: a row per partner and interval.
links = pd.read_parquet(f"{BASE}/data/county_links.parquet")
mine = (links["county_id_1"] == county_id) | (links["county_id_2"] == county_id)
print(links[mine].drop(columns="event_ids").to_string())
print(mine.sum(), "links")
```

## R

The R recipes use base R, with no package. They read the CSV files as text.

### Load a table with the right types (R)

```r
base <- "https://andrewjoung.com/county-changes"

# Read every column as text, so that no code loses its leading zero.
read_table <- function(name) {
  read.csv(paste0(base, "/data/", name, ".csv"), colClasses = "character",
           na.strings = "", encoding = "UTF-8")
}
counties <- read_table("counties")
print(counties$fips[counties$county_id == "al-county-baldwin"])

# Then convert the number columns in use.
links <- read_table("county_links")
links$census_after <- as.integer(links$census_after)
str(links)
cat(nrow(links), "links\n")
```

### Map a county panel to units (R)

```r
base <- "https://andrewjoung.com/county-changes"
start <- "1920"  # the last start census at or before the panel's first year

# A panel with a five-character text code, one row per county and year.
# For a numeric code: panel$fips <- sprintf("%05d", panel$fips)
panel <- data.frame(
  fips = c("13121", "13041", "13203", "13121"),
  year = c(1920, 1920, 1920, 1940),
  value = c(100, 20, 10, 150)
)

units <- read.csv(paste0(base, "/data/county_units.csv"),
                  colClasses = "character", na.strings = "")
keep <- units$start_census == start & !is.na(units$fips)
units <- units[keep, c("fips", "unit_id")]
panel <- merge(panel, units, by = "fips", all.x = TRUE)
# A code that finds no unit: the county ended before the start census,
# or the code is no standard code. Look the county up in counties.
stopifnot(!anyNA(panel$unit_id))
# A total is right only where the panel has a value for every member of the
# unit that exists in that year. A missing value must not count as zero.
stopifnot(!anyNA(panel$value))
by_unit <- aggregate(value ~ unit_id + year, data = panel, FUN = sum)
print(by_unit)
```

### Pull one county's history (R)

```r
base <- "https://andrewjoung.com/county-changes"
read_table <- function(name) {
  read.csv(paste0(base, "/data/", name, ".csv"), colClasses = "character",
           na.strings = "", encoding = "UTF-8")
}

# Find the id. A name can repeat within a state, so check `unit` as well.
counties <- read_table("counties")
found <- counties$state_abbr == "GA" & counties$name == "Fulton"
county_id <- counties$county_id[found]  # ga-county-fulton
stopifnot(length(county_id) == 1)

# Every event about the county, from its own side and from its partners'.
# %in% treats a blank id as no match, where == returns NA.
changes <- read_table("county_changes")
about <- changes$county_id %in% county_id | changes$partner_id %in% county_id
history <- changes[about, ]
history <- history[order(history$census_after, history$event_id), ]
columns <- c("census_before", "census_after", "event_year", "event_type",
             "county_id", "partner_id", "quote")
print(history[, columns], row.names = FALSE)
cat(nrow(history), "events\n")

# The same changes, each counted one time: a row per partner and interval.
links <- read_table("county_links")
mine <- links$county_id_1 %in% county_id | links$county_id_2 %in% county_id
print(links[mine, names(links) != "event_ids"], row.names = FALSE)
cat(sum(mine), "links\n")
```

## Stata

The Stata recipes use Stata 14 or later. They read the CSV files, with every column as text.

### Load a table with the right types (Stata)

```stata
* A CSV file carries no types. Read every column as text, so that no code
* loses its leading zero, then convert the number columns in use.
import delimited using "https://andrewjoung.com/county-changes/data/counties.csv", varnames(1) ///
    stringcols(_all) bindquote(strict) encoding("utf-8") clear
describe
list county_id fips if county_id == "al-county-baldwin"

import delimited using "https://andrewjoung.com/county-changes/data/county_links.csv", varnames(1) ///
    stringcols(_all) bindquote(strict) encoding("utf-8") clear
destring census_before census_after pools_through, replace
display _N " links"
```

### Map a county panel to units (Stata)

```stata
* The start census: the last one at or before the panel's first year.
local start 1920

* Read every column as text, so that no code loses its leading zero.
import delimited using "https://andrewjoung.com/county-changes/data/county_units.csv", varnames(1) ///
    stringcols(_all) bindquote(strict) encoding("utf-8") clear
keep if start_census == "`start'" & fips != ""
keep fips unit_id
tempfile units
save `units'

* A panel with a five-character text code, one row per county and year.
* For a numeric code: generate str5 fips = string(code, "%05.0f")
clear
input str5 fips int year double value
"13121" 1920 100
"13041" 1920 20
"13203" 1920 10
"13121" 1940 150
end

merge m:1 fips using `units', keep(master match)
* A code that finds no unit: the county ended before the start census,
* or the code is no standard code. Look the county up in counties.
assert _merge == 3
* A total is right only where the panel has a value for every member of the
* unit that exists in that year. A missing value must not count as zero.
assert !missing(value)
collapse (sum) value, by(unit_id year)
list unit_id year value
```

### Pull one county's history (Stata)

```stata
* Find the id. A name can repeat within a state, so check unit as well.
import delimited using "https://andrewjoung.com/county-changes/data/counties.csv", varnames(1) ///
    stringcols(_all) bindquote(strict) encoding("utf-8") clear
list county_id unit name if state_abbr == "GA" & name == "Fulton"

* Every event about the county, from its own side and from its partners'.
import delimited using "https://andrewjoung.com/county-changes/data/county_changes.csv", varnames(1) ///
    stringcols(_all) bindquote(strict) encoding("utf-8") clear
keep if county_id == "ga-county-fulton" | partner_id == "ga-county-fulton"
* A year read as text sorts as text. Convert the year columns in use.
destring census_before census_after event_year, replace
sort census_after event_id
list census_before census_after event_year event_type county_id partner_id
display _N " events"

* The same changes, each counted one time: a row per partner and interval.
import delimited using "https://andrewjoung.com/county-changes/data/county_links.csv", varnames(1) ///
    stringcols(_all) bindquote(strict) encoding("utf-8") clear
keep if county_id_1 == "ga-county-fulton" | county_id_2 == "ga-county-fulton"
list county_id_1 county_id_2 census_before census_after pools_through
display _N " links"
```

## The rules in full

Eleven rules, each with its reason. The notes on the data, [data/NOTES.md](data/NOTES.md), define the terms (event, partner, link, unit, start census and pool) and give the exact rules that build the links and the units.

1. **Read every code as text.** `fips`, `unit_id` and every other code is text with leading zeros. A numeric read turns `01003` into `1003`. The Parquet files carry the types. A CSV read must set them.
2. **Join to outside data on `fips`.** `fips` is the standard five-digit code, which outside data carries. The book prints other codes for some counties, and the tables do not hold them. It gives the 14 counties of Vermont the codes of Arkansas (`05001` where the standard code is `50001`).
3. **Join the tables to each other on `county_id`.** 127 counties have a blank `fips`: counties that ended before 1930, 6 areas of Alaska that ended between 1950 and 1970, areas that the book reports without a code, and 6 rows for islands of Hawaii. A join on `fips` drops them. The id columns are filled on every row of `counties`, `county_links` and `county_units`. In `county_changes`, a blank `county_id` means that the event is about something with no row in `counties`. A blank `partner_id` means a rename, an event that names no partner, or a partner with no row.
4. **Use one start census at a time.** `county_units` stacks 20 start censuses. Keep the rows of one before a merge. For a panel that begins between two censuses, take the census before its first year. A panel that ends before 1990 can use the same units, and the script's option `--end-census` builds finer ones for it.
5. **Select the counties of the 1990 census with `fips_source`.** The 3,141 counties of the 1990 census are the rows of `counties` with `fips_source` equal to `census_1990`. A filter on `last_census` equal to 1990 keeps 5 more rows, for islands of Hawaii that are no counties.
6. **Date a change by its census interval.** `census_before` and `census_after` name the two censuses that a change fell between. The book prints a year for 248 of 4,127 events, and `event_year` is blank on the others. Oklahoma has a census of 1907, so a change there between 1900 and 1910 is dated 1900–1907 or 1907–1910. An interval can span several censuses (1810–1850), and a change dated to one census has the same year in both columns. 17 links and 31 events have no interval, and both columns are blank. A filter on the interval must treat a blank as no match. In R, `==` returns NA on a blank and `%in%` does not. In Stata, a blank year becomes a missing number when the column is converted, and a missing number is larger than every year.
7. **Count changes between two counties in `county_links`.** One change can appear as several events in `county_changes`, one from each county's side. `county_links` merges them into one row per pair of counties and census interval. An event makes a link when it is a birth, an abolition, a boundary change or a reporting combination between two counties that both have a row in `counties`. The other 218 of 4,127 events, every rename among them, make no link. Count those in `county_changes`.
8. **A unit is fixed as far as the book's notes record changes.** The book's notes leave out some changes, and Part IV of the book counts some of those as significant. A change that the book's notes leave out pools nothing, so the boundary of a unit can still move.
9. **The tables end at the 1990 census.** A panel that runs past 1990 requires the later changes from another source. The Census Bureau lists them: https://www.census.gov/programs-surveys/geography/technical-documentation/county-changes.html
10. **An early start census gives large units.** Every county formed after the start census pools with the counties it was formed from. By start census, the units number 3,126 for 1980, 3,047 for 1920, 2,722 for 1900, 1,550 for 1850 and 723 for 1790. The largest unit of the 1790 start holds 181 counties. Take the latest start census that the panel allows.
11. **Three common conventions are left out.** The units do not make Alaska one unit, do not make the five counties of New York City one unit, and do not add an independent city of Virginia to the county it came from. The script `code/build_units.py` has an option for each: `--alaska-one-unit`, `--nyc-one-unit` and `--virginia-city-folds`. An option requires `--out`, a folder for the variant, so that no variant replaces the published files.
