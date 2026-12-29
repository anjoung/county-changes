# Historical county changes, 1790–1990: notes on the data

The data dictionary, `README.md`, defines every column and says in short how the units are built. These notes hold the rest: how the data was made, what to watch for, the exact rules, and the changes from version 1.

## How it was made, and what to watch for

The book was read page by page from the scan by claude-opus-5-5 through the Claude Agent SDK, one call per page; every item the reader doubted was flagged, and the author ruled on each kind of doubt. The column `flagged` of `county_changes` is 1 on every event that the reader doubted or the author ruled on: 323 of 4,127. The assembly, the links, the units and the checks against the book's own county counts are plain Python on the per-page reads. After an independent check of the units, the author ruled on 28 events on 2026-12-23, each by its event id. 3 of them are events added from Note 2 of the District of Columbia, and they carry the next claim ids of that note (`p39-f4-c1` to `p39-f4-c3`). One partner of that day rests on a source outside the book. The book prints "To Gage, Lawrence" for Clay (old), Nebraska, and no county of Nebraska is named Lawrence. The partner Lancaster (`p112-t0-r18-c1`) comes from the Newberry Library's Atlas of Historical County Boundaries. The Census Bureau publishes Excel copies of the book. Its copies of Parts III and IV each hold a sheet "General Notes" with corrections to the scan. On 2026-12-26 the author took 5 corrected cells into the build: `event_year` of 3 events of New York, and the Part IV date of Columbus County, North Carolina and Kings County, New York, the census since which the book counts no significant change. The published tables hold the corrected years. The Part IV dates are among the columns that version 2 does not publish. The same sheet dates the birth of Nassau County, New York (`p125-f11-c0`), to 1898. That event keeps 1899, because the Newberry atlas dates the birth to 1 January 1899. On the same day the author ruled on 15 events that describe the census of 1790. The assembly had given them the interval 1780–1790, by arithmetic on their year, and no census was taken in 1780. Their interval is 1790–1790. On 2026-12-27 the author ruled on 7 births. A note of the book says where a county's land was at an earlier census, and the reader had taken that census as the year of the birth. Each of these births lies between that census and the next one, at which the county first appears, and its `event_year` is blank. 133 other events whose year is a census year keep the decade before that census as their interval. On 2026-12-28 the author ruled on 19 events. A further independent check of the units and a comparison of origins and destinations with the atlas had found them. In 9 of them the book names a county of an earlier census, and the assembly had matched a later row of the same name. The partner is the row with a figure at that census. In 7 births the atlas names another county in the place of one that the book prints, and the partner follows the atlas. In 6 of them the atlas's boundaries show none of the new county's land in the county that the book prints. In the other, the birth of Coffee, Georgia, the book prints the county as an origin of itself. With Lancaster, the partners of 8 events rest on the atlas. The birth of Mountrail, North Dakota, from Ward (`p132-t0-r36-c0`) lies between 1900 and 1910 and has no year. The assembly had dated the birth to 1870–1880. Mountrail's row has no figure for 1900. One event describes an earlier Armstrong County, South Dakota (`p157-f2-c6`), and has no partner. One event of Alexandria city, Virginia (`p185-f2-c1`), takes Arlington as its partner, where the assembly had matched the city itself. On the same day the author ruled on 30 more events, after a review of the tables, the documents and the pages. Of them, 8 stand on the row that their words describe. For 7 of them the assembly had matched a later county or a city of the same name, and for 1 it had matched no row. Another 21 are renames that give the name a county had at one census, as in "1870: Baker". Each holds that census in both census columns and no year. Of the 21, 6 also carry the ruling on the census of 1790. The last event takes a partner that has a row (`p158-f9-c5`). Every dated event has a census interval, and a year as well where the book prints one. This is census reporting, not legal history. Alaska and Virginia follow the book's own conventions. The file ends where the book does, at the 1990 census. The Census Bureau's list of county changes after 1990 is used inside the project for its own county units and is not part of this file. The check against Bailey and Goodman-Bacon (2015) is at `https://andrewjoung.com/county-changes/bgb.html`.

## Hazards

- **Counties with no standard code.** 127 counties have a blank `fips`: counties that ended before 1930 and 6 areas of Alaska that ended between 1950 and 1970, for which the book prints a decimal code of its own, units with no code at all, and 6 island rows of Hawaii, which are no counties though their `unit` reads `county`.
- **Undated links.** 17 links carry no census interval: their `census_before` and `census_after` are blank. They pool at every start census up to the last census of both counties, which can be more than the truth needs. `--no-undated` drops them.

| `county_id_1` | `county_id_2` | Kinds | `pools_through` |
|---|---|---|---|
| `hi-county-honolulu` | `hi-county-palmyra` | boundary_change | 1950 |
| `sd-county-armstrong` | `sd-county-cheyenne-river-reservation` | reported_with | 1900 |
| `va-city-alexandria` | `va-county-fairfax` | boundary_change | 1980 |
| `va-city-chesapeake` | `va-county-norfolk` | reported_with | 1960 |
| `va-city-galax` | `va-county-carroll` | reported_with | 1980 |
| `va-city-hampton` | `va-county-elizabeth-city` | reported_with | 1950 |
| `va-city-lynchburg` | `va-county-bedford` | boundary_change | 1980 |
| `va-city-newport-news` | `va-county-elizabeth-city` | boundary_change | 1950 |
| `va-city-newport-news` | `va-county-warwick` | reported_with | 1950 |
| `va-city-norfolk` | `va-county-norfolk` | reported_with | 1960 |
| `va-city-norfolk` | `va-county-princess-anne` | boundary_change | 1960 |
| `va-city-portsmouth` | `va-county-norfolk` | reported_with | 1960 |
| `va-city-richmond` | `va-county-chesterfield` | boundary_change | 1980 |
| `va-city-south-norfolk` | `va-county-norfolk` | reported_with | 1960 |
| `va-city-suffolk` | `va-county-nansemond` | reported_with | 1970 |
| `va-city-virginia-beach` | `va-county-princess-anne` | reported_with | 1960 |
| `va-city-williamsburg` | `va-county-york` | boundary_change | 1980 |

- **Large units at early start censuses.** A county formed late was carved from older counties, and each carving pools. For an early start census the chains run long, and one unit can span states. This is a property of fixed boundaries over two centuries, not an error.

| Start census | Counties | Units | Largest unit |
|---|---|---|---|
| 1790 | 3,285 | 723 | 181 |
| 1800 | 3,285 | 783 | 181 |
| 1810 | 3,285 | 840 | 147 |
| 1820 | 3,284 | 953 | 108 |
| 1830 | 3,282 | 1,095 | 108 |
| 1840 | 3,281 | 1,318 | 108 |
| 1850 | 3,281 | 1,550 | 108 |
| 1860 | 3,278 | 1,981 | 75 |
| 1870 | 3,260 | 2,185 | 75 |
| 1880 | 3,244 | 2,454 | 75 |
| 1890 | 3,237 | 2,631 | 75 |
| 1900 | 3,199 | 2,722 | 63 |
| 1910 | 3,174 | 2,876 | 25 |
| 1920 | 3,170 | 3,047 | 7 |
| 1930 | 3,170 | 3,093 | 7 |
| 1940 | 3,168 | 3,093 | 7 |
| 1950 | 3,167 | 3,097 | 7 |
| 1960 | 3,159 | 3,100 | 7 |
| 1970 | 3,154 | 3,111 | 7 |
| 1980 | 3,146 | 3,126 | 3 |

- **Miller (old), Arkansas.** The row `ar-county-miller-old` has figures for 1820 and 1830. The book says that the area reported as Miller in 1830 lay in Mexico, now Texas, and it names no county that took the area (event `p29-f6-c1`, with a ruling of 2026-12-23). At the start censuses 1790 to 1820 the row is pooled with Sevier and Hempstead, through the birth of Sevier. At the 1830 start it is a unit of its own, and its figure is of an area outside Arkansas.
- **Units with no 1990 code.** At most 11 units at one start census hold no county whose `fips_source` is `census_1990`. Their `unit_id` is a `county_id`, not a code.
- **Reservations, nations and districts.** The book reports some of them as rows, and they are counties here. Others appear only in notes and have no row.
- **Years that follow the Census Bureau's corrections.** 3 events of New York (`p125-f8-c0`, `p125-f8-c1`, `p125-f11-c1`) have `event_year` 1898 where the scan prints 1899, and their `quote` keeps the scan's words. The section "How it was made, and what to watch for" names the source.
- **Partners that follow the atlas.** 8 events take their `partner_id` from the Newberry Library's atlas, and their `quote` does not name it. Their `quote` keeps the scan's words. The table of rulings under "Changes from version 1" gives the ground of each.

## The rules for links

Six words. An *event* is a row of `county_changes`: one thing the book says about one county. The *partner* is the other county that an event names. A *link* is a row of `county_links`. A *unit* is a set of counties to add together. The *start census* is the first census of a panel. To *pool* counties is to put them in one unit.

`county_links` is built from `county_changes` by these rules.

1. **Which events.** An event makes a link when all of these hold. Its `event_type` is `birth`, `abolition`, `reported_with` or `boundary_change`. Its `county_id` is filled. Its `partner_id` is filled. The two ids differ. 3,909 of the 4,127 events qualify.
2. **No link.** A `rename` makes no link. An event of the kind `other` makes no link, even where it names a partner. An event with a blank `county_id` or a blank `partner_id` makes no link. The section "Events that make no link" lists them.
3. **The pair.** The two ids are put in sort order: `county_id_1` is the smaller and `county_id_2` the larger. So each pair appears one way round. Sort order here and below is byte order, character by character: a hyphen comes before a digit, and a digit before a letter. So `mo-county-st-francois` comes before `mo-county-ste-genevieve`. Some programs sort text by other rules unless told.
4. **Merging.** Events with the same pair, the same `census_before` and the same `census_after` are one link. A blank equals a blank here. `event_ids` lists the `event_id` of every event behind the link, in sort order.
5. **Kinds.** `birth`, `abolition`, `reported_with` and `boundary_change` are 1 when at least one event of that kind is behind the link. One link can carry several kinds.
6. **`small_part`** is 1 when every event behind the link has the `partner_role` `minor_origin` or `minor_destination`.
7. **Undated links.** A link is undated when its `census_after` is blank. Its `census_before` is then blank as well. Every dated link has both.
8. **`pools_through`** is the last start census at which the link pools its two counties. The start censuses are 1790, 1800 and so on to 1980. Three cases set it.
    - *A dated link with `reported_with` 0* pools at every start census before its `census_after`. `pools_through` is the last start census that is smaller than `census_after`: 1840 for a `census_after` of 1850, 1900 for 1907. It is blank for a `census_after` of 1790.
    - *A dated link with `reported_with` 1* is a reporting combination. It also pools at its own census, because that census prints the two counties as one figure. `pools_through` is the last start census that is smaller than or equal to `census_after`: 1850 for 1850, 1900 for 1907.
    - *An undated link* pools at every start census up to the last census of both of its counties. `pools_through` is the last start census that is smaller than or equal to the smaller of the two `last_census` values in `counties`: 1980 for two counties present in 1990, 1960 where one county has its last census in 1960. It is blank where a county has a blank `last_census`.
9. **Order of the rows.** By `county_id_1`, `county_id_2`, `census_before` and `census_after`, with a blank after every year.

## The rules for units

`county_units` is built from `county_links` and `counties`, once for each start census.

1. **Start censuses.** 1790, 1800 and so on to 1980: twenty in all.
2. **Rows.** A county has a row at a start census when `present` holds that census or a later one. A county whose last census is before the start census has no row at that start. Every county has a census in `present`, so every county has a row at the 1790 start.
3. **Pooling links.** At a start census, a link pools when its `pools_through` is that census or a later one.
4. **Units.** Counties that a chain of pooling links connects are one unit: if A pools with B and B pools with C, then A, B and C are one unit. A county that no pooling link touches is a unit of its own.
5. **`unit_id`.** The lowest `fips` among the members whose `fips_source` is `census_1990`. Where no member is a 1990 county, the first `county_id` among the members in sort order. A unit's id can differ from one start census to the next, because its members differ.
6. **`unit_size`.** The number of rows of the unit at that start census. The column `fips` repeats the county's `fips` in `counties`.
7. **A check.** Under these rules every pooling link names two counties that have a row at that start census. The script `build_units.py` checks this and stops if it fails.
8. **Order of the rows.** By `start_census`, then `county_id`.

**How to use the units.** Keep the rows of your start census, merge them to your data on `county_id` or on `fips`, and add up within `unit_id`. A county of your data that finds no row had no population at your start census or later. `county_links` shows where its territory went.

**The end of a panel.** The units hold still through 1990, the last census of the book. A panel that ends sooner gets units that are correct and a little coarser than it needs, because a change after its last year still pools. The script's option `--end-census` builds units for a shorter panel, by the rules of the next section. The book holds no change after 1990, so a panel that runs past 1990 needs the later changes from another source.

## The rules for a shorter panel

The option `--end-census E` of the script builds the two tables for a panel that ends at the census E, a year after 1790 and before 1990. The published files are built with the default end census of 1990, and none of the rules below acts on them. With an end census, each rule below takes the place of the rule above that it names. Every other rule stays as it is.

1. **Start censuses.** Every tenth year from 1790 that is smaller than E: 1790 to 1840 for an end census of 1850. This replaces unit rule 1.
2. **Rows.** A county has a row at a start census S when `present` holds a census from S to E, both included. A county with no census in that range has no row at S. This replaces unit rule 2.
3. **Links inside the panel.** `county_links` keeps every link, built by link rules 1 to 7 and 9. A link is *inside the panel* when one of these holds.
    - It is undated.
    - Its `census_before` is smaller than E. A dated link with a blank `census_before` counts here as well, and the published data has none.
    - Its `census_before` equals E, and either its `reported_with` is 1 or its `census_before` equals its `census_after`. Such a link can affect the census at its `census_before`: "enumerated with McPherson in 1900-10" covers the census of 1900.
4. **`pools_through`.** For a link inside the panel, link rule 8 sets it, with the start censuses of rule 1 in place of 1790 to 1980. So no value is later than the last start census before E. An undated link still takes the two `last_census` values as `counties` has them, even where they are later than E. For a link outside the panel `pools_through` is blank, and the link pools at no start census. This replaces link rule 8.
5. **Pooling links.** As unit rule 3: at a start census S, a link pools when its `pools_through` is S or later.
6. **Chains through a county with no row.** At a start census S, a pooling link can name a county that has no row at S, because every census of that county from S on comes after E. The county still carries the chain. Take every county that a pooling link names at S, with or without a row. Counties that a chain of pooling links connects are one set, as in unit rule 4. A unit is the counties with a row in one set. A county with no row is in no unit and has no row in `county_units`. A county with a row that no pooling link touches is a unit of its own. This replaces unit rule 4.
7. **`unit_id` and `unit_size`.** As unit rules 5 and 6, over the counties with a row. `unit_id` is the lowest `fips` among the unit's rows whose `fips_source` is `census_1990`, else the first `county_id` among its rows in sort order. `unit_size` counts the unit's rows.
8. **No stop.** Unit rule 7 is a check of the default end census, where no pooling link names a county with no row. With an end census the script does not stop. It prints the counties with no row that carried a chain, each with the first and the last start census at which it did.
9. **The convention options.** With an end census, `--alaska-one-unit` and `--nyc-one-unit` join the counties that have a row. `--virginia-city-folds` changes how long a link inside the panel pools: a link between a Virginia city and a Virginia county takes the `pools_through` of an undated link under rule 4, unless its own date gives a later one. The option brings no link into the panel. A dated link outside the panel has a blank `pools_through`, folded or not.

**A worked example.** Take an end census of 1850. Newport News city, Virginia, has its first census in 1900, so it has no row at any start census. Two undated links name it, one with Elizabeth City County and one with Warwick County, and each has a `pools_through` of 1840. At every start census from 1790 to 1840 the two counties are one unit of two rows, joined through the city, and the city has no row.

**What to watch for in a shorter panel.**

- **The rule can pool more than a panel needs.** In the example the city did not exist in 1850, and the two counties are pooled all the same, because an undated link pools for as long as both of its counties last. The published file pools the same two counties at every start census through 1950. The script's list of the counties that carried a chain shows where to look.
- **A county reported with another before its own first figure.** With an end census of 1800, Mifflin County, Pennsylvania, is a unit of its own. The census of 1800 reported Centre County with Mifflin, and Centre was formed from Mifflin, Northumberland and Huntingdon. The data dates those three births to 1800–1810, because Centre's first figure of its own is of 1810, so the three links are outside the panel. Mifflin's figure of 1800 then covers territory that Northumberland and Huntingdon held in 1790. A user of such a panel pools the three counties by hand.

## Conventions the units leave out

- **Alaska as one unit.** The book reports Alaska by two districts through 1900, by four judicial divisions from 1910 to 1950, and by boroughs and census areas from 1960. `--alaska-one-unit` puts every unit of Alaska (`state_abbr` `AK`) that has a row in one unit at every start census.
- **New York City as one unit.** `--nyc-one-unit` puts New York, Kings, Queens, Bronx and Richmond counties in one unit at every start census.
- **The Virginia city folds.** An independent city of Virginia is often added to the county it was formed from, whatever the date. `--virginia-city-folds` makes every link between a Virginia city and a Virginia county pool as an undated link does: at every start census up to the last census of both, and never for less long than its own date gives. Such a link has `state_abbr` `VA` for both counties and the `unit` `city` for exactly one of them.

## Events that make no link

218 of the 4,127 events make no link. Each is counted once, in the first group below that fits, so the groups add up to 218.

- **Renames:** 92 events. The partner of a rename is another name of the same county, so `partner_id` is blank.
- **The kind `other`:** 49 events. They describe what a census figure covered or how a boundary stood, not a transfer between two counties. 11 of them name a partner.

| `event_id` | County | Partner named | Interval |
|---|---|---|---|
| `p43-f3-c0` | Escambia, FL | Walton | 1820–1830 |
| `p43-f5-c1` | Jackson, FL | Washington | 1820–1830 |
| `p43-f6-c0` | Walton, FL | Washington | 1820–1830 |
| `p54-t0-r11-c0` | Maui, HI | Lanai | 1890–1900 |
| `p82-t0-r37-c0` | Ouachita, LA | Washita | undated |
| `p115-f5-c0` | Carson City city, NV | Ormsby | 1960–1970 |
| `p125-f8-c2` | Richmond, NY | Staten Island Borough | 1970–1980 |
| `p144-f2-c0` | Osage, OK | Osage Reservation | 1890–1900 |
| `p153-f1-c0` | Marlboro, SC | Cheraws District | 1790–1790 |
| `p158-f9-c5` | Crow Creek Reservation, SD | Lower Brule Reservation | 1880–1890 |
| `p195-f3-c0` | Portage, WI | Columbia | 1830–1840 |

- **Births that name no partner:** 24 events. The book says that the county was formed and names no county of origin.

| `event_id` | County | Interval |
|---|---|---|
| `p29-f6-c0` | Miller (old), AR | 1810–1820 |
| `p29-f6-c3` | Miller, AR | 1870–1880 |
| `p39-f4-c0` | Remainder, DC | 1800–1810 |
| `p43-f1-c3` | St. Lucie, FL | 1900–1910 |
| `p51-f42-c1` | Randolph, GA | 1820–1830 |
| `p52-f3-c0` | Walton, NC | 1800–1810 |
| `p64-f2-c13` | Wabash, IN | 1830–1840 |
| `p93-f3-c1` | Crawford, MI | 1870–1880 |
| `p98-f0-c3` | Lac qui Parle, MN | 1870–1880 |
| `p109-f2-c1` | Big Horn, MT | 1910–1920 |
| `p115-f4-c0` | Rio Virgin, NV | 1860–1870 |
| `p130-f16-c0` | Walton, NC | 1800–1810 |
| `p138-f14-c2` | Wayne, OH | 1810–1820 |
| `p157-f2-c5` | Armstrong, SD | 1870–1880 |
| `p158-f2-c0` | Jackson, SD | 1880–1890 |
| `p158-f3-c0` | Shannon, SD | 1870–1880 |
| `p158-f5-c0` | Todd (old), SD | 1860–1870 |
| `p162-f22-c1` | Sevier, TN | 1790–1800 |
| `p172-f1-c0` | Bexar (district), TX | 1860–1870 |
| `p172-f3-c0` | Dawson (old), TX | 1850–1860 |
| `p172-f3-c3` | Dawson, TX | 1870–1880 |
| `p172-f4-c0` | Kenedy, TX | 1910–1920 |
| `p185-f2-c0` | Arlington, VA | 1800–1810 |
| `p187-f2-c1` | San Juan, WA | 1870–1880 |

- **Boundary changes that name no partner:** 18 events. The book says that the county's boundary changed and names no other county.

| `event_id` | County | Interval |
|---|---|---|
| `p23-f3-c1` | Aleutians East Borough, AK | 1980–1990 |
| `p23-f4-c1` | Aleutians West Census Area, AK | 1980–1990 |
| `p23-f5-c1` | Dillingham Census Area, AK | 1970–1980 |
| `p23-f5-c2` | Dillingham Census Area, AK | 1980–1990 |
| `p24-t0-r5-c0` | Bethel Census Area, AK | 1970–1980 |
| `p24-t0-r10-c1` | Haines Borough, AK | 1970–1980 |
| `p24-t0-r12-c1` | Kenai Peninsula Borough, AK | 1970–1980 |
| `p24-t0-r23-c1` | Prince of Wales-Outer Ketchikan Census Area, AK | 1970–1980 |
| `p24-t0-r26-c1` | Skagway-Yakutat-Angoon Census Area, AK | 1970–1980 |
| `p24-t0-r27-c0` | Southeast Fairbanks Census Area, AK | 1970–1980 |
| `p24-t0-r32-c0` | Yukon-Koyukuk Census Area, AK | 1970–1980 |
| `p24-f0-c1` | Lake and Peninsula Borough, AK | 1980–1990 |
| `p24-f1-c4` | North Slope Borough, AK | 1970–1980 |
| `p24-f2-c2` | Northwest Arctic Borough, AK | 1970–1980 |
| `p24-f2-c3` | Northwest Arctic Borough, AK | 1980–1990 |
| `p24-f3-c1` | Valdez-Cordova Census Area, AK | 1970–1980 |
| `p43-f2-c2` | DeSoto, FL | 1960–1970 |
| `p195-f4-c0` | Winnebago, WI | 1840–1850 |

- **A county with no row:** 15 more events are about something that has no row in `counties`: a reservation, a fort, a part of a park or a name that groups several units. Their `county_id` is blank. In all, 16 events have a blank `county_id`, and earlier groups hold the rest.

| `event_id` | Named | Kind | Partner named |
|---|---|---|---|
| `p55-f1-c0` | Yellowstone National Park (Idaho portion), ID | reported_with | Fremont |
| `p97-f1-c0` | White Earth Indian Reservation, MN | abolition | Becker |
| `p97-f1-c1` | White Earth Indian Reservation, MN | abolition | Clearwater |
| `p97-f1-c2` | White Earth Indian Reservation, MN | abolition | Mahnomen |
| `p157-f3-c0` | Yankton Indian Reservation, SD | reported_with | Charles Mix |
| `p157-f4-c0` | Fort Sisseton, SD | reported_with | Day |
| `p185-f39-c0` | Allegheny/cities, VA | birth | Botetourt |
| `p185-f39-c1` | Allegheny/cities, VA | birth | Bath |
| `p185-f39-c2` | Allegheny/cities, VA | birth | Monroe |
| `p185-f42-c0` | Carroll/city, VA | birth | Grayson |
| `p185-f48-c0` | Roanoke/cities, VA | birth | Botetourt |
| `p185-f48-c1` | Roanoke/cities, VA | birth | Montgomery |
| `p185-f51-c0` | Wise/city, VA | birth | Russell |
| `p185-f51-c1` | Wise/city, VA | birth | Scott |
| `p185-f51-c2` | Wise/city, VA | birth | Lee |

- **A partner with no row:** 20 more events name a partner and have a blank `partner_id`. Earlier groups hold the other events that name a partner and have a blank `partner_id`: every rename, and 4 events of the kind `other`. The partner is a reservation, a district, a state, Indian lands or a name that the book does not list, with 2 exceptions. The event `p39-f3-c0` names Alexandria County, the earlier name of Arlington, Virginia, which has a row. Its partner stays blank by a ruling of 2026-12-23, because the District's note names Alexandria County only to say that its figures exclude it. The event `p157-f2-c6` describes an earlier Armstrong County, South Dakota, which has no row. The event stands on the row of the later county of that name, and it names Hutchinson County, which has a row. By a ruling of 2026-12-28 the event has no partner and makes no link.

| `event_id` | County | Kind | Partner named |
|---|---|---|---|
| `p24-f1-c0` | North Slope Borough, AK | birth | Barrow |
| `p24-f2-c0` | Northwest Arctic Borough, AK | birth | Kobuk Census Area |
| `p39-f3-c0` | Dist. of Columbia, DC | boundary_change | Alexandria County |
| `p52-f3-c1` | Walton, NC | reported_with | Georgia |
| `p52-f3-c2` | Walton, NC | abolition | North Carolina |
| `p93-f7-c0` | Mackinac, MI | reported_with | Michilimackinac Civil District |
| `p93-f7-c1` | Macomb, MI | reported_with | Huron Civil District |
| `p93-f7-c2` | Monroe, MI | reported_with | Erie Civil District |
| `p93-f7-c3` | Wayne, MI | reported_with | Detroit Civil District |
| `p96-t0-r15-c0` | Clay, MN | birth | Mahkata |
| `p97-f2-c0` | Clearwater, MN | birth | White Earth Indian Reservation |
| `p98-t0-r5-c0` | Otter Tail, MN | birth | Mahkata |
| `p140-t0-r25-c0` | Garfield, OK | birth | Indian lands |
| `p140-t0-r28-c0` | Grant, OK | birth | Indian lands |
| `p140-t0-r37-c0` | Kay, OK | birth | Indian lands |
| `p140-t0-r53-c0` | Noble, OK | birth | Indian lands |
| `p142-t0-r4-c1` | Pawnee, OK | birth | Indian lands |
| `p142-t0-r21-c0` | Woods, OK | birth | Indian lands |
| `p142-t0-r22-c0` | Woodward, OK | birth | Indian lands |
| `p157-f2-c6` | Armstrong, SD | abolition | Hutchinson County |

## The script

`../code/build_units.py` reads `county_changes.csv` and `counties.csv` and writes `county_links.csv` and `county_units.csv`. It needs Python 3.10 or later and pandas 2 or later, and nothing else. With no option it rebuilds the two published files. An option that changes a rule needs `--out`, so that a variant never replaces the published files.

| Option | Effect |
|---|---|
| `--data FOLDER` | Where the two input files are. Default: the `data` folder beside the script's own folder. |
| `--out FOLDER` | Where the two results go. Default: the data folder. |
| `--no-small-parts` | An event with the `partner_role` `minor_origin` or `minor_destination` makes no link. |
| `--no-boundary-changes` | An event of the kind `boundary_change` makes no link. A link drops only when a boundary change is its one kind. |
| `--no-undated` | An event with no census interval makes no link. |
| `--end-census YEAR` | The panel ends at this census (default 1990). The section "The rules for a shorter panel" gives its rules in full, with what to watch for. |
| `--alaska-one-unit` | See "Conventions the units leave out". |
| `--nyc-one-unit` | See "Conventions the units leave out". |
| `--virginia-city-folds` | See "Conventions the units leave out". |

The units follow the book's events, except in the partners of 8 events. Those partners rest on a source outside the book, as the section "How it was made, and what to watch for" says. Three conventions that researchers often apply are left out. Each is an option of the script.

## Changes from version 1

- `county_id` and `partner_id` are new, and `county_id` is the key of `counties`.
- `fips` holds the standard code, and `fips_source` says where it comes from. In version 1, `fips` and `county_fips` held the code as the book prints it: codes of its own for the 14 counties of Vermont, `08105` for both Rio Grande and Routt, Colorado, and a decimal code for a county abolished before 1930 and for 6 areas of Alaska that ended between 1950 and 1970. Version 2 does not publish the printed code. Version 1 had no code for 12 counties of the 1990 census (4 of Arkansas, 2 of Georgia, 2 of New York, 4 of Ohio). Version 2 holds their codes.
- `state_abbr` is new and stands for the state.
- `flagged` is new. It is 1 on the 323 events that the reader doubted or the author ruled on.
- `first_census` and `last_census` are whole numbers (`1820`, not `1820.0`).
- `county_links` and `county_units` are new, with the script that builds them.
- The JSON copies are gone. Every table comes as CSV and Parquet.
- The two rows of the Cheyenne and Arapaho Reservation, Oklahoma, are one row, `ok-county-cheyenne-and-arapaho-reservation`. Version 1 has a second row under the spelling Arapahoe, with no population. So `counties` has 3,285 rows against 3,286.
- **Columns that version 2 does not publish.** The four tables hold 36 columns. The build holds 34 more, of which version 1 published 26, and version 1 had 3 that are gone. The table says where the content of each stands now.

| Table | Column | In version 1 | Now |
|---|---|---|---|
| `county_changes` | `state` | yes | `state_abbr` in `counties`, by `county_id`. The state's name follows from it. |
| `county_changes` | `state_abbr` | no | `state_abbr` in `counties`, by `county_id`. |
| `county_changes` | `state_fips` | no | `state_abbr` in `counties`, by `county_id`. The state's two-digit code follows from it. |
| `county_changes` | `unit` | yes | `unit` in `counties`, by `county_id`. |
| `county_changes` | `county` | yes | `name` in `counties`, by `county_id`. |
| `county_changes` | `county_fips` | yes | `fips` in `counties`, by `county_id`: the standard code. Version 1 held the code as the book prints it, which is not published. |
| `county_changes` | `county_fips_printed` | no | Not published: the code as the book prints it. |
| `county_changes` | `partner_county` | yes | `name` in `counties`, by `partner_id`. Where `partner_id` is blank, the book's words in `quote` name the partner. |
| `county_changes` | `partner_unit` | yes | `unit` in `counties`, by `partner_id`. |
| `county_changes` | `partner_state` | yes | `state_abbr` in `counties`, by `partner_id`. |
| `county_changes` | `partner_fips` | yes | `fips` in `counties`, by `partner_id`: the standard code. Version 1 held the code as the book prints it. |
| `county_changes` | `partner_fips_printed` | no | Not published: the partner's code as printed. |
| `county_changes` | `when` | yes | Not published: the book's dating phrase. `event_year` holds a printed year, and `quote` the book's words. |
| `county_changes` | `population_moved` | yes | Not published: a population that the book attaches to the event. `quote` holds the book's words. |
| `county_changes` | `printed_page` | yes | `pdf_page` minus 11. |
| `county_changes` | `location` | yes | Not published: the note or the Notes column. The words in `quote` find the place on the scan page. |
| `county_changes` | `reason` | yes | `flagged` is 1 where the cell was filled. The rulings of December 2026 are listed below. |
| `county_changes` | `ruled` | yes | `flagged` is 1 where the cell was filled. The rulings of December 2026 are listed below. |
| `county_changes` | `checked` | yes | `flagged` is 1 where the cell was filled. The rulings of December 2026 are listed below. |
| `county_changes` | `confident` | yes | Gone. It held one value in every row. |
| `county_changes` | `reason_code` | yes | Gone. It held one value in every row. |
| `county_changes` | `corrected` | yes | Gone. It held one value in every row. |
| `counties` | `state` | yes | The state's name follows from `state_abbr`. |
| `counties` | `state_fips` | no | The state's two-digit code follows from `state_abbr`. |
| `counties` | `fips_printed` | no | Not published: the code as the book prints it, which is version 1's `fips`. |
| `counties` | `gaps` | yes | The censuses between `first_census` and `last_census` that `present` does not hold. |
| `counties` | `see_notes` | yes | Not published: the note numbers of the county's Notes cell. |
| `counties` | `notes` | yes | Not published: the county's Notes cell. What it says about a change is in `county_changes`. |
| `counties` | `sections` | yes | Not published: the section of the state's table. |
| `counties` | `pages` | yes | Not published: the scan pages of the county's table rows. |
| `counties` | `n_rows` | yes | Not published: the number of table rows read for the county. |
| `counties` | `unit_key` | yes | Not published: a mark of Virginia's independent cities, which `unit` gives as `city`. |
| `counties` | `p4_first_census` | yes | Not published: Part IV's first census for the county. |
| `counties` | `no_change_since` | yes | Not published: Part IV's census since which the book counts no significant change. |
| `counties` | `part4_id` | yes | Not published: the county's line in Part IV. |
| `county_links` | `undated` | no | A link is undated when its `census_before` and `census_after` are blank. |
| `county_links` | `n_statements` | no | The count of the ids in `event_ids`. |

- **The rulings of December 2026.** After an independent check of the units, the author ruled on 28 events on 2026-12-23. 3 of them are new events. 2 keep every other cell as it was. The others hold a county, a partner or a census interval that version 1 has otherwise or has blank. On 2026-12-26, 4 events took a ruling that rests on the corrections the Census Bureau prints with its Excel copies of the book: `event_year` is 1898 for `p125-f8-c0`, `p125-f8-c1`, `p125-f11-c1`, where version 1 has 1899, and `p125-f11-c0` keeps 1899. On the same day 15 events about the census of 1790 took the interval 1790–1790, where version 1 has 1780–1790. On 2026-12-27, 7 births took the interval from the census that their note names to the next one, where version 1 has the decade before that census. Their `event_year` is blank, where version 1 has that census. One of them, `p158-f8-c0`, also carries a ruling of 2026-12-23. On 2026-12-28, 19 events took a ruling. Of them, 17 hold a partner other than the one version 1 has. The event `p157-f2-c6` has no partner, where version 1 names one. The event `p132-t0-r36-c0` has the interval 1900–1910, where version 1 has 1870–1880. On the same day, 30 more events took a ruling. Of them, 7 hold a county other than the one version 1 has, and 1 holds a county where version 1 names one that has no row. Another 21 are renames with a blank `event_year`, where version 1 has a census. Of the 21, 15 hold that census in both census columns, where version 1 has the decade before it. The other 6 also carry a ruling of 2026-12-26. The event `p158-f9-c5` holds a partner row, where version 1 names the partner with no code. The 103 rulings are on 96 events, and each event has `flagged` 1. The table gives what changed and the ground of each ruling, in the words of the build. A ground can name a column that version 2 does not publish.

| Date | `event_id` | What changed | Ground |
|---|---|---|---|
| 2026-12-23 | `p109-f3-c0` | partner: Yellowstone Nat.Pk.(pt.), Wyoming | The partner is the row of the park in Wyoming, across the state line. |
| 2026-12-23 | `p116-f3-c0` | partner: Todd (old), South Dakota | The partner is across the state line: Todd (old), South Dakota. Statement p158-f5-c1 is the same transfer seen from South Dakota. |
| 2026-12-23 | `p140-t0-r37-c1` | partner: Nez Perce (Oakland) Reservation, Oklahoma | The Notes cell prints "Nez Perce Reservation". The row is named Nez Perce (Oakland) Reservation, and its own Notes cell says "To Kay". |
| 2026-12-23 | `p142-t0-r27-c1` | partner: Pottawatomie, Oklahoma | The Notes cell prints "Pottawattomie", a spelling of Pottawatomie. |
| 2026-12-23 | `p144-f11-c8` | partner: Le Flore, Oklahoma | The note prints "Leflore", a spelling of Le Flore. |
| 2026-12-23 | `p154-f3-c0` | partner: Sumter, South Carolina; interval 1810-1850 | The note prints "Sumter District", and the row is Sumter. The note prints "from 1810 through 1850", so the interval is 1810 to 1850. |
| 2026-12-23 | `p154-f4-c0` | partner: Charleston, South Carolina | The note prints "Charleston District", and the row is Charleston. |
| 2026-12-23 | `p154-f5-c0` | partner: Marlboro, South Carolina | The note prints "Cheraws (Marlboro) District", and the row is Marlboro. |
| 2026-12-23 | `p154-t0-r18-c0` | partner: Standing Rock Reservation (pt.), South Dakota | The Notes cell prints "Standing Rock Reservation". The row is named Standing Rock Reservation (pt.). |
| 2026-12-23 | `p154-t0-r6-c0` | partner: Standing Rock Reservation (pt.), South Dakota | The Notes cell prints "Standing Rock Reservation". The row is named Standing Rock Reservation (pt.). |
| 2026-12-23 | `p158-f0-c2` | partner: Standing Rock Reservation (pt.), South Dakota | The note prints "Cheyenne River and Standing Rock Indian Reservations". This statement is about the second, and its row is named Standing Rock Reservation (pt.). |
| 2026-12-23 | `p158-f5-c1` | partner: Boyd, Nebraska | The partner is across the state line: Boyd, Nebraska. Statement p116-f3-c0 is the same transfer seen from Nebraska. |
| 2026-12-23 | `p158-f8-c0` | partner: Dewey, South Dakota | The note prints "Rusk". Statement p158-f0-c0 says that Dewey was reported in 1880 as Rusk. |
| 2026-12-23 | `p24-t0-r17-c1` | partner: Skagway-Yakutat-Angoon Census Area, Alaska | The Notes cell prints "Skagway-Yakutat". The row is named Skagway-Yakutat-Angoon Census Area, and its own Notes cell says "1960-70: Skagway-Yakutat". |
| 2026-12-23 | `p83-f4-c1` | partner: East Carroll, Louisiana | The note prints "Carroll". The Notes cell of East Carroll says "1840-70: Carroll", so Carroll is the earlier name of East Carroll. |
| 2026-12-23 | `p39-f4-c1` | new statement: Georgetown city reported with Dist. of Columbia, 1810-1890 | Added by ruling. Note 2 runs across scan pages 39 and 40. The table gives the three subdivisions a population from 1810 through 1890 and gives the row of the District none. |
| 2026-12-23 | `p39-f4-c2` | new statement: Washington city reported with Dist. of Columbia, 1810-1890 | Added by ruling. Note 2 runs across scan pages 39 and 40. The table gives the three subdivisions a population from 1810 through 1890 and gives the row of the District none. |
| 2026-12-23 | `p39-f4-c3` | new statement: Remainder reported with Dist. of Columbia, 1810-1890 | Added by ruling. Note 2 runs across scan pages 39 and 40. The table gives the three subdivisions a population from 1810 through 1890 and gives the row of the District none. |
| 2026-12-23 | `p125-f12-c0` | interval 1890-1900 | The note prints two years, 1874 and 1895. The interval is that of the later year. |
| 2026-12-23 | `p125-f3-c1` | interval 1890-1900 | The note prints two years, 1874 and 1895. The interval is that of the later year. |
| 2026-12-23 | `p53-f3-c0` | interval 1930-1970 | The note prints "in 1930-1950 and in 1970". The interval runs from the first of these censuses to the last. |
| 2026-12-23 | `p150-f7-c0` | county: Lycoming; partner: Northumberland; interval 1790-1800 | Note 19 prints "Northumberland: *Lycoming." The book prints the two names in the wrong order. The row of Lycoming points to note 19, its first census is 1800, and the note stands in the place of Lycoming among the notes. |
| 2026-12-23 | `p112-t0-r18-c1` | partner: Lancaster, Nebraska | The book prints "To Gage, Lawrence" (scan page 112) and has no Lawrence County in Nebraska, a misprint of the book for Lancaster. The Newberry Atlas of Historical County Boundaries says of Lancaster on 15 February 1864: "LANCASTER gained part of CLAY (original, extinct); CLAY eliminated." (Neb. Terr. Laws 1864, 9th reg. sess., pp. 254-256). It says the same of Gage. |
| 2026-12-23 | `p39-f3-c0` | reason and ruling only | The note says that the figures of the District exclude Alexandria County. Note 2 of Virginia counts that area in the totals of Virginia for 1800-1840 (scan page 185). The figures of the two rows need no pooling. |
| 2026-12-23 | `p93-f5-c0` | county: Isle Royal, Michigan; interval 1870-1880 | Note 4B names no county of its own. The row of Isle Royal points to note 4B and has figures for 1880 and 1890. The interval runs from the census before its first census to that census. |
| 2026-12-23 | `p93-f5-c1` | county: Isle Royal, Michigan; interval 1890-1900 | Note 4B names no county of its own. The row of Isle Royal points to note 4B and has figures for 1880 and 1890. The interval runs from its last census to the next census. |
| 2026-12-23 | `p29-f6-c1` | reason and ruling only | The area reported as Miller in 1830 lay in Mexico, now Texas. The book names no county that took it, so the figure of 1830 has no link. |
| 2026-12-23 | `p185-f29-c0` | partner: Richmond County in place of Richmond city | Note 29 is headed "Richmond, Westmoreland" and stands among the county notes. The row of Richmond County points to note 29, and the row of Richmond city points to note C32. The first assembly matched the partner to Richmond city. |
| 2026-12-26 | `p125-f8-c0` | event_year 1898 in place of 1899 | The sheet "General Notes" of the Census Bureau's Excel copy of Part III says: "For New York: Notes 3, 8, 11, and 12 should be “1898” not “1899” (5 places)." The scan prints 1899, and the when and quote cells keep the scan's words. |
| 2026-12-26 | `p125-f8-c1` | event_year 1898 in place of 1899 | The sheet "General Notes" of the Census Bureau's Excel copy of Part III says: "For New York: Notes 3, 8, 11, and 12 should be “1898” not “1899” (5 places)." The scan prints 1899, and the when and quote cells keep the scan's words. |
| 2026-12-26 | `p125-f11-c1` | event_year 1898 in place of 1899 | The sheet "General Notes" of the Census Bureau's Excel copy of Part III says: "For New York: Notes 3, 8, 11, and 12 should be “1898” not “1899” (5 places)." The scan prints 1899, and the when and quote cells keep the scan's words. |
| 2026-12-26 | `p125-f11-c0` | reason and ruling only | The sheet "General Notes" of the Census Bureau's Excel copy of Part III says: "For New York: Notes 3, 8, 11, and 12 should be “1898” not “1899” (5 places)." Its corrected Note 11 reads "In 1898 Nassau County was formed from Queens". The Newberry Library's Atlas of Historical County Boundaries dates the creation of Nassau to 1899-01-01 (N.Y. Laws 1899, 121st sess., ch. 588). |
| 2026-12-26 | `p153-f1-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p154-f0-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p154-f7-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p154-f13-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p154-f14-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p154-f16-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p162-f13-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p162-f22-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p185-f5-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p185-f22-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p185-f22-c1` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p185-f24-c1` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p185-f29-c1` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p191-f9-c0` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-26 | `p192-f1-c1` | interval 1790-1790 in place of 1780-1790 | The interval 1780-1790 came from arithmetic on the year 1790. No census was taken in 1780, and the statement describes the census of 1790. |
| 2026-12-27 | `p98-f0-c0` | interval 1860-1870 in place of 1850-1860, and a blank event_year in place of 1860 | The note says where the land was at the census of 1860. It prints no year of the birth, and the row first appears at the census of 1870. |
| 2026-12-27 | `p98-f2-c0` | interval 1900-1910 in place of 1890-1900, and a blank event_year in place of 1900 | The note says where the land was at the census of 1900. It prints no year of the birth, and the row first appears at the census of 1910. |
| 2026-12-27 | `p158-f8-c0` | interval 1880-1890 in place of 1870-1880, and a blank event_year in place of 1880 | The note says where the land was at the census of 1880. It prints no year of the birth, and the row first appears at the census of 1890. |
| 2026-12-27 | `p158-f9-c0` | interval 1880-1890 in place of 1870-1880, and a blank event_year in place of 1880 | The note says where the land was at the census of 1880. It prints no year of the birth, and the row first appears at the census of 1890. |
| 2026-12-27 | `p158-f9-c1` | interval 1880-1890 in place of 1870-1880, and a blank event_year in place of 1880 | The note says where the land was at the census of 1880. It prints no year of the birth, and the row first appears at the census of 1890. |
| 2026-12-27 | `p158-f11-c0` | interval 1880-1890 in place of 1870-1880, and a blank event_year in place of 1880 | The note says where the land was at the census of 1880. It prints no year of the birth, and the row first appears at the census of 1890. |
| 2026-12-27 | `p158-f12-c0` | interval 1880-1890 in place of 1870-1880, and a blank event_year in place of 1880 | The note says where the land was at the census of 1880. It prints no year of the birth, and the row first appears at the census of 1890. |
| 2026-12-28 | `p112-t0-r33-c0` | partner: Grant (old), Nebraska, in place of Grant | The Notes cell prints "*Grant" for a birth between 1870 and 1880. The row with a figure for 1870 is Grant (old), and the row of Grant begins in 1890. |
| 2026-12-28 | `p112-t0-r34-c1` | partner: Grant (old), Nebraska, in place of Grant | The Notes cell prints "*Lincoln, Grant, Kearney" for a birth between 1870 and 1880. The row with a figure for 1870 is Grant (old), and the row of Grant begins in 1890. |
| 2026-12-28 | `p112-t0-r38-c1` | partner: Grant (old), Nebraska, in place of Grant | The Notes cell prints "*Lincoln, Grant, Kearney" for a birth between 1870 and 1880. The row with a figure for 1870 is Grant (old), and the row of Grant begins in 1890. |
| 2026-12-28 | `p112-t0-r46-c1` | partner: Grant (old), Nebraska, in place of Grant | The Notes cell prints "*Jackson, Grant" for a birth between 1870 and 1880. The row with a figure for 1870 is Grant (old), and the row of Grant begins in 1890. |
| 2026-12-28 | `p112-t0-r47-c1` | partner: Grant (old), Nebraska, in place of Grant | The Notes cell prints "*Jackson, Grant" for a birth between 1870 and 1880. The row with a figure for 1870 is Grant (old), and the row of Grant begins in 1890. |
| 2026-12-28 | `p114-t0-r25-c0` | partner: Grant (old), Nebraska, in place of Grant | The Notes cell prints "*Grant" for a birth between 1870 and 1880. The row with a figure for 1870 is Grant (old), and the row of Grant begins in 1890. |
| 2026-12-28 | `p114-t0-r35-c0` | partner: Grant (old), Nebraska, in place of Grant | The Notes cell prints "To Grant, Lincoln" for an abolition between 1860 and 1870. The row with a figure for 1870 is Grant (old), and the row of Grant begins in 1890. |
| 2026-12-28 | `p132-t0-r34-c0` | partner: Williams (old), North Dakota, in place of Williams | The Notes cell prints "*Williams" for a birth between 1880 and 1890. The row with figures for 1880 and 1890 is Williams (old), and the row of Williams begins in 1900. |
| 2026-12-28 | `p185-f15-c2` | partner: Roanoke County in place of Roanoke city | The note prints "*Botetourt, Giles, Roanoke, Monroe (WV)" for a birth between 1850 and 1860. Roanoke County has figures from 1840, and the row of Roanoke city begins in 1900. The assembly matched the partner to Roanoke city. |
| 2026-12-28 | `p79-f7-c1` | partner: Knox, Kentucky, in place of Knott | The note prints "*Harlan, Knott". The Newberry Library's Atlas of Historical County Boundaries says of Bell on 1867-08-01: "JOSH BELL (now BELL) created from HARLAN and KNOX." It dates the creation of Knott to 1884-05-15. |
| 2026-12-28 | `p79-f9-c1` | partner: Lincoln, Kentucky, in place of Livingston | The note prints "*Mercer, Livingston". The Newberry Library's Atlas of Historical County Boundaries says of Boyle on 1842-03-01: "BOYLE created from LINCOLN and MERCER." |
| 2026-12-28 | `p79-f20-c2` | partner: Hart, Kentucky, in place of Hardin | The note prints "*Warren, Grayson, Hardin". The Newberry Library's Atlas of Historical County Boundaries says of Edmonson on 1825-02-01: "EDMONSON created from GRAYSON, HART, and WARREN." |
| 2026-12-28 | `p79-f50-c3` | partner: Pendleton, Kentucky, in place of Harrison | The note prints "*Franklin, Scott, Gallatin; Harrison". The Newberry Library's Atlas of Historical County Boundaries says of Owen on 1819-04-01: "OWEN created from FRANKLIN, GALLATIN, PENDLETON, and SCOTT." |
| 2026-12-28 | `p80-f3-c1` | partner: Logan, Kentucky, in place of Warren | The note prints "*Christian, Warren." The Newberry Library's Atlas of Historical County Boundaries says of Todd on 1820-04-01: "TODD created from CHRISTIAN and LOGAN." |
| 2026-12-28 | `p30-t0-r11-c2` | partner: Polk, Arkansas, in place of Montgomery | The Notes cell prints "*Crawford, Scott; Montgomery". The Newberry Library's Atlas of Historical County Boundaries says of Sebastian on 1851-01-06: "SEBASTIAN created from CRAWFORD, SCOTT, and a small area of POLK." |
| 2026-12-28 | `p51-f24-c2` | partner: Ware, Georgia, in place of the county itself | The note prints "*Telfair, Irwin, Coffee, Clinch." It names the county as an origin of itself. The Newberry Library's Atlas of Historical County Boundaries says of Coffee on 1854-02-09: "COFFEE created from CLINCH, IRWIN, TELFAIR, and WARE." |
| 2026-12-28 | `p132-t0-r36-c0` | interval 1900-1910 in place of 1870-1880 | The Notes cell prints "*Ward; part of Ward in 1900". The row has figures for 1880 and 1890 and again from 1910, and the row of Ward begins in 1890. The Newberry Library's Atlas of Historical County Boundaries says of Mountrail on 1909-01-16: "MOUNTRAIL re-created from WARD". The birth from Ward lies between 1900 and 1910, and the book prints no year of it. |
| 2026-12-28 | `p157-f2-c6` | partner: blank in place of Hutchinson, South Dakota | The note says that an earlier Armstrong County was part of Hutchinson County by 1880. The row is the later Armstrong County, with figures from 1890. The earlier county has no row, so the event names no partner row and makes no link. |
| 2026-12-28 | `p185-f2-c1` | partner: Arlington County in place of Alexandria city | The note says that a portion was reported as Alexandria city, independent of the county, from 1900. The county is Alexandria County, the row of Arlington. The assembly matched the partner to the city itself. |
| 2026-12-28 | `p185-f2-c0` | county: Arlington County in place of Alexandria city | The note says "This area became Alexandria County in 1801". Alexandria County is the row of Arlington. The assembly matched the event to Alexandria city, whose first census is 1900. |
| 2026-12-28 | `p185-f2-c2` | county: Arlington County in place of Alexandria city, and other name: Alexandria in place of Arlington | The note says "Alexandria County was renamed Arlington in 1920". The county of the event is the row of Arlington, and its other name is Alexandria. The assembly matched the event to Alexandria city. |
| 2026-12-28 | `p39-f4-c0` | county: Remainder in place of Washington city | The note says that the portion of the District ceded by Maryland became Washington County in 1801. Note 3 says that the row Remainder was reported as Washington County (event p40-f1-c0). The assembly matched the event to Washington city. |
| 2026-12-28 | `p109-f2-c0` | county: Custer in place of Big Horn, and other name: Big Horn in place of Custer | The note says "The first Big Horn County was renamed Custer in 1877." The county of the event is the row of Custer, and its other name is Big Horn. The assembly matched the event to the later Big Horn County, whose first census is 1920. |
| 2026-12-28 | `p187-f3-c0` | county: Stevens in place of none, and other name: Spokane in place of Stevens | The note says "The first Spokane County was renamed Stevens in 1864." The county of the event is the row of Stevens, and its other name is Spokane. The assembly matched no row, and the row of Spokane begins in 1880. |
| 2026-12-28 | `p158-f9-c5` | partner: Lower Brule Reservation, South Dakota, with the role counterpart | The note says that 86 non-Indians were counted on the Crow Creek and Lower Brule reservations together. Lower Brule Reservation has a row. The reader gave the partner no role, so the assembly matched no row. The event is of the kind other and makes no link. |
| 2026-12-28 | `p52-f3-c0` | county: Walton, North Carolina, in place of Walton, Georgia | Note 76 of Georgia describes the first Walton County, which a review of the State boundary placed in North Carolina. That county is a row of North Carolina's table, with a figure for 1810. The assembly matched the event to the later Walton County of Georgia, whose first census is 1820. |
| 2026-12-28 | `p52-f3-c1` | county: Walton, North Carolina, in place of Walton, Georgia | Note 76 of Georgia describes the first Walton County, which a review of the State boundary placed in North Carolina. That county is a row of North Carolina's table, with a figure for 1810. The assembly matched the event to the later Walton County of Georgia, whose first census is 1820. |
| 2026-12-28 | `p52-f3-c2` | county: Walton, North Carolina, in place of Walton, Georgia | Note 76 of Georgia describes the first Walton County, which a review of the State boundary placed in North Carolina. That county is a row of North Carolina's table, with a figure for 1810. The assembly matched the event to the later Walton County of Georgia, whose first census is 1820. |
| 2026-12-28 | `p21-f3-c4` | interval 1870-1870 in place of 1860-1870, and a blank event_year in place of 1870 | The book prints "1870: Baker", the name that the county had at the census of 1870. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p21-f9-c2` | interval 1870-1870 in place of 1860-1870, and a blank event_year in place of 1870 | The book prints "1870: Sanford", the name that the county had at the census of 1870. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p29-f2-c3` | interval 1880-1880 in place of 1870-1880, and a blank event_year in place of 1880 | The book prints "1880: Dorsey", the name that the county had at the census of 1880. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p72-t0-r11-c0` | interval 1860-1860 in place of 1850-1860, and a blank event_year in place of 1860 | The book prints "1860: Lykins", the name that the county had at the census of 1860. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p72-t0-r15-c0` | interval 1880-1880 in place of 1870-1880, and a blank event_year in place of 1880 | The book prints "1880: Kansas", the name that the county had at the census of 1880. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p72-t0-r17-c0` | interval 1860-1860 in place of 1850-1860, and a blank event_year in place of 1860 | The book prints "1860: Dorn", the name that the county had at the census of 1860. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p79-f7-c2` | interval 1870-1870 in place of 1860-1870, and a blank event_year in place of 1870 | The book prints "1870: Josh Bell", the name that the county had at the census of 1870. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p84-t0-r5-c0` | interval 1810-1810 in place of 1800-1810, and a blank event_year in place of 1810 | The book prints "1810: Baton Rouge", the name that the county had at the census of 1810. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p98-t0-r35-c2` | interval 1860-1860 in place of 1850-1860, and a blank event_year in place of 1860 | The book prints "1860: Toombs", the name that the county had at the census of 1860. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p100-t0-r32-c0` | interval 1800-1800 in place of 1790-1800, and a blank event_year in place of 1800 | The book prints "1800: Pickering", the name that the county had at the census of 1800. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p101-f10-c3` | interval 1880-1880 in place of 1870-1880, and a blank event_year in place of 1880 | The book prints "1880: Sumner", the name that the county had at the census of 1880. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p104-t0-r43-c2` | interval 1840-1840 in place of 1830-1840, and a blank event_year in place of 1840 | The book prints "1840: Rives", the name that the county had at the census of 1840. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p137-f5-c1` | interval 1800-1800 in place of 1790-1800, and a blank event_year in place of 1800 | The book prints "1800: Cayahoga", the label of a census. It prints no year of a change of name. The county's first figure is of 1810, and the table keeps the book's label. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p194-t0-r3-c2` | interval 1860-1860 in place of 1850-1860, and a blank event_year in place of 1860 | The book prints "1860: Dallas", the name that the county had at the census of 1860. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p196-t0-r7-c1` | interval 1860-1860 in place of 1850-1860, and a blank event_year in place of 1860 | The book prints "1860: Bad Ax", the name that the county had at the census of 1860. It prints no year of a change of name. The reader had taken that census as the year of the event. |
| 2026-12-28 | `p154-f0-c0` | a blank event_year in place of 1790 | The book prints the name that the county had at the census of 1790. It prints no year of a change of name. The ruling of 2026-12-26 gave the event the interval 1790-1790 and left the year. |
| 2026-12-28 | `p154-f7-c0` | a blank event_year in place of 1790 | The book prints the name that the county had at the census of 1790. It prints no year of a change of name. The ruling of 2026-12-26 gave the event the interval 1790-1790 and left the year. |
| 2026-12-28 | `p154-f13-c0` | a blank event_year in place of 1790 | The book prints the name that the county had at the census of 1790. It prints no year of a change of name. The ruling of 2026-12-26 gave the event the interval 1790-1790 and left the year. |
| 2026-12-28 | `p154-f14-c0` | a blank event_year in place of 1790 | The book prints the name that the county had at the census of 1790. It prints no year of a change of name. The ruling of 2026-12-26 gave the event the interval 1790-1790 and left the year. |
| 2026-12-28 | `p154-f16-c0` | a blank event_year in place of 1790 | The book prints the name that the county had at the census of 1790. It prints no year of a change of name. The ruling of 2026-12-26 gave the event the interval 1790-1790 and left the year. |
| 2026-12-28 | `p162-f13-c0` | a blank event_year in place of 1790 | The book prints the name that the county had at the census of 1790. It prints no year of a change of name. The ruling of 2026-12-26 gave the event the interval 1790-1790 and left the year. |
