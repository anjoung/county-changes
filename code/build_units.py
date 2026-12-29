"""Build the links and the units of the county changes data from its events.

Part of "Historical county changes, 1790-1990", read from Forstall (1996),
Population of States and Counties of the United States: 1790 to 1990.

Reads, from the data folder:
    county_changes.csv   one row per event, one thing the book says about one county
    counties.csv         one row per county
Writes, into the output folder:
    county_links.csv     one row per pair of counties and census interval
    county_units.csv     one row per start census and county

A link joins two counties that exchanged territory, or that the census reported
together, in one census interval. A unit is a set of counties to add together
so that its outer boundary holds still from a start census to the end census,
as far as the book records changes. The start census is the first census of a
panel.

Run it with no option to rebuild the two published files:

    python build_units.py

It then reads ../data beside this script's folder and writes there. Every
option that changes a rule needs --out, so that a variant never replaces the
published files:

    python build_units.py --no-small-parts --out my_units

    --no-small-parts        an event that gives the partner a small part
                            (minor_origin, minor_destination) makes no link
    --no-boundary-changes   a boundary-change event makes no link
    --no-undated            an event with no census interval makes no link
    --end-census YEAR       the panel ends at this census (default 1990); a
                            county with no population inside the panel gets
                            no row and still carries a chain of links
    --alaska-one-unit       every county of Alaska is one unit
    --nyc-one-unit          the five counties of New York City are one unit
    --virginia-city-folds   a link between a Virginia independent city and a
                            county pools whatever its date

Needs Python 3.10 or later and pandas 2 or later (run with pandas 2.2 and 3.1).
Nothing else.
"""

import argparse
import os
import sys

import pandas as pd

# %% Constants -----------------------------------------------------------------------
# The kinds of event that make a link. A rename and an event of the kind
# "other" make none.
KINDS = ["birth", "abolition", "reported_with", "boundary_change"]
# The roles by which the book marks a very small part (its semicolon).
MINOR_ROLES = ["minor_origin", "minor_destination"]
FIRST_START = 1790
LAST_CENSUS = 1990
NEW_YORK_CITY = [
    "ny-county-bronx",
    "ny-county-kings",
    "ny-county-new-york",
    "ny-county-queens",
    "ny-county-richmond",
]
PAIR = ["county_id_1", "county_id_2"]
LINK_KEY = [*PAIR, "census_before", "census_after"]
LINK_COLUMNS = [*LINK_KEY, *KINDS, "small_part", "pools_through", "event_ids"]
UNIT_COLUMNS = ["start_census", "county_id", "fips", "unit_id", "unit_size"]
RULE_OPTIONS = [
    "no_small_parts",
    "no_boundary_changes",
    "no_undated",
    "alaska_one_unit",
    "nyc_one_unit",
    "virginia_city_folds",
]
HERE = os.path.dirname(os.path.abspath(__file__))

# %% Arguments -----------------------------------------------------------------------
parser = argparse.ArgumentParser(
    description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
)
parser.add_argument(
    "--data",
    default=os.path.normpath(os.path.join(HERE, "..", "data")),
    help="folder with county_changes.csv and counties.csv",
)
parser.add_argument("--out", help="folder for the two results (default: --data)")
parser.add_argument("--no-small-parts", action="store_true")
parser.add_argument("--no-boundary-changes", action="store_true")
parser.add_argument("--no-undated", action="store_true")
parser.add_argument("--end-census", type=int, default=LAST_CENSUS)
parser.add_argument("--alaska-one-unit", action="store_true")
parser.add_argument("--nyc-one-unit", action="store_true")
parser.add_argument("--virginia-city-folds", action="store_true")
args = parser.parse_args()
END = args.end_census
variant = END != LAST_CENSUS or any(getattr(args, name) for name in RULE_OPTIONS)
out = args.out or args.data
if variant and os.path.abspath(out) == os.path.abspath(args.data):
    parser.error("an option that changes a rule needs --out, away from --data")
if not FIRST_START < END <= LAST_CENSUS:
    parser.error(f"--end-census must be after {FIRST_START} and at most {LAST_CENSUS}")
# The start censuses: every tenth year from 1790 that comes before the end census.
STARTS = list(range(FIRST_START, END, 10))


# %% Helpers -------------------------------------------------------------------------
def require(condition, message):
    """Stop the script with a message when a check fails.

    Args:
        condition: Bool, what must hold.
        message: String, what to say when it does not.
    """
    if not condition:
        sys.exit(f"build_units.py stopped: {message}")


def read(name):
    """Read one file of the dataset with every cell as text.

    Args:
        name: String, the file's name in the data folder.

    Returns:
        DataFrame of strings, missing where the cell is blank.
    """
    return pd.read_csv(
        os.path.join(args.data, name), dtype=str, keep_default_na=False, na_values=[""]
    )


def whole(values):
    """Turn a column of text into whole numbers.

    Args:
        values: Series of strings such as "1840", missing where blank.

    Returns:
        Series of whole numbers (Int64), missing where blank.
    """
    return pd.to_numeric(values).astype("Int64")


def last_start(limit):
    """Return the last start census at or before each year.

    Args:
        limit: Series of whole numbers (Int64): the last year at which a link
            still pools. Missing where it pools at no start census.

    Returns:
        Series of whole numbers (Int64): a start census, missing where no
        start census is at or before the year.
    """
    start = ((limit - FIRST_START) // 10 * 10 + FIRST_START).clip(upper=STARTS[-1])
    return start.where((limit >= FIRST_START).fillna(False))


def group_roots(pairs, members):
    """Group the counties that chains of pairs connect.

    Args:
        pairs: Iterable of two-item tuples of county ids, each in `members`.
        members: List of every county id to place: the counties with a row
            and, with an end census, the counties with no row that carry a
            chain.

    Returns:
        Dict from each county id to the first id, in sort order, of its group.
    """
    root = {member: member for member in members}

    def find(member):
        """Return the first id of a county's group, shortening the path to it.

        Args:
            member: String, a county id.

        Returns:
            String, the county id that stands for the group.
        """
        while root[member] != member:
            root[member] = root[root[member]]
            member = root[member]
        return member

    for left, right in pairs:
        root_left, root_right = find(left), find(right)
        if root_left != root_right:
            root[max(root_left, root_right)] = min(root_left, root_right)
    return {member: find(member) for member in members}


def chain(members):
    """Return the pairs that join a list of counties into one group.

    Args:
        members: List of county ids.

    Returns:
        List of two-item tuples, each id paired with the next.
    """
    return list(zip(members[:-1], members[1:], strict=True))


# %% 1. Read ---------------------------------------------------------------------------
events = read("county_changes.csv").assign(
    census_before=lambda table: whole(table["census_before"]),
    census_after=lambda table: whole(table["census_after"]),
)
counties = read("counties.csv").assign(
    last_census=lambda table: whole(table["last_census"])
)
require(events["event_id"].is_unique, "event_id repeats in county_changes.csv")
require(counties["county_id"].is_unique, "county_id repeats in counties.csv")
half_dated = events["census_before"].notna() & events["census_after"].isna()
require(
    not half_dated.any(),
    "an event has a census_before and no census_after: "
    + " ".join(events.loc[half_dated, "event_id"]),
)

# %% 2. Links --------------------------------------------------------------------------
# Links, rules 1 and 2: an event makes a link when its kind is one of the
# four, it names its own county and a partner county by id, and the two differ.
makes_link = (
    events["event_type"].isin(KINDS)
    & events["county_id"].notna()
    & events["partner_id"].notna()
    & (events["county_id"] != events["partner_id"])
)
if args.no_small_parts:
    makes_link &= ~events["partner_role"].isin(MINOR_ROLES)
if args.no_boundary_changes:
    makes_link &= events["event_type"] != "boundary_change"
if args.no_undated:
    makes_link &= events["census_after"].notna()
behind = events[makes_link]
first_is_own = behind["county_id"] < behind["partner_id"]
behind = behind.assign(
    county_id_1=behind["county_id"].where(first_is_own, behind["partner_id"]),
    county_id_2=behind["partner_id"].where(first_is_own, behind["county_id"]),
    small_part=behind["partner_role"].isin(MINOR_ROLES),
    **{kind: behind["event_type"] == kind for kind in KINDS},
)
# Links, rules 3 to 6: the pair in sort order, and one link for the events
# with the same pair and the same census interval.
links = (
    behind.groupby(LINK_KEY, dropna=False, sort=False)
    .agg(
        **{kind: (kind, "max") for kind in KINDS},
        small_part=("small_part", "min"),
        event_ids=("event_id", lambda v: " ".join(sorted(v))),
    )
    .reset_index()
    .sort_values(LINK_KEY, na_position="last", ignore_index=True)
)
links = links.assign(
    **{flag: links[flag].astype(int) for flag in [*KINDS, "small_part"]}
)
# Links, rule 7: a link is undated when its census_after is blank. Its
# census_before is then blank as well.
undated = links["census_after"].isna()

# Links, rule 8: the last start census at which each link pools. A dated link
# pools at every start census before its census_after. A reporting combination
# also pools at its census_after, because that census prints the two counties
# as one figure. An undated link pools up to the last census of both counties.
last_census = counties.set_index("county_id")["last_census"]
both_last = (
    pd.concat(
        [
            last_census.reindex(links["county_id_1"]).reset_index(drop=True),
            last_census.reindex(links["county_id_2"]).reset_index(drop=True),
        ],
        axis=1,
    )
    .min(axis=1, skipna=False)
    .astype("Int64")
)
limit = (links["census_after"] - 1 + links["reported_with"]).where(~undated, both_last)
if args.virginia_city_folds:
    where = counties.set_index("county_id")[["state_abbr", "unit"]]
    first, second = (
        where.reindex(links[column]).reset_index(drop=True) for column in PAIR
    )
    fold = (
        (first["state_abbr"] == "VA")
        & (second["state_abbr"] == "VA")
        & ((first["unit"] == "city") != (second["unit"] == "city"))
    )
    # A folded link pools as an undated link does, and never for less long
    # than its own date gives.
    later = (both_last > limit).fillna(False) | limit.isna()
    limit = limit.where(~(fold & later), both_last)
# With an end census, a dated link pools only when its interval begins before
# the end. A reporting combination, and a link dated to one census, also pools
# when its census_before is the end census itself, because that census can be
# one the link affects ("enumerated with McPherson in 1900-10" is 1900 to
# 1910). Without an end census every link passes.
before = links["census_before"]
affects_before = (links["reported_with"] == 1) | (before == links["census_after"])
in_panel = (
    undated
    | (before < END).fillna(True)
    | (affects_before & (before == END)).fillna(False)
)
links = links.assign(pools_through=last_start(limit).where(in_panel))[LINK_COLUMNS]

# %% 3. Units --------------------------------------------------------------------------
censuses = (
    counties.assign(census=counties["present"].str.split())
    .explode("census")
    .dropna(subset=["census"])
    .assign(census=lambda table: whole(table["census"]))[["county_id", "census"]]
)
is_1990_county = counties["fips_source"] == "census_1990"
code_1990 = counties[is_1990_county].set_index("county_id")["fips"]
alaska = set(counties.loc[counties["state_abbr"] == "AK", "county_id"])
blocks = []
carriers = []
for start in STARTS:
    # Units, rule 2: a county has a row when the book gives it a population at
    # the start census or later, up to the end census.
    has_census = censuses["census"].between(start, END)
    members = sorted(censuses.loc[has_census, "county_id"].unique())
    has_row = set(members)
    # Units, rule 3: the links that pool at this start census.
    pools = (links["pools_through"] >= start).fillna(False)
    pairs = list(
        zip(
            links.loc[pools, "county_id_1"],
            links.loc[pools, "county_id_2"],
            strict=True,
        )
    )
    named = {county for pair in pairs for county in pair}
    no_row = sorted(named - has_row)
    if END == LAST_CENSUS:
        # Units, rule 7: with the default end census, no pooling link names a
        # county with no row. Stop when one does.
        missing = links["county_id_1"].isin(no_row) | links["county_id_2"].isin(no_row)
        require(
            not no_row,
            f"at the start census {start} a pooling link names a county with "
            f"no row:\n{links[pools & missing].to_string()}",
        )
    # Shorter panel, rule 6: with an end census, a pooling link can name a
    # county with no row. That county still carries the chain. It is grouped
    # with the others and gets no row of its own.
    carriers += [(county, start) for county in no_row]
    if args.alaska_one_unit:
        pairs += chain([member for member in members if member in alaska])
    if args.nyc_one_unit:
        pairs += chain([member for member in NEW_YORK_CITY if member in has_row])
    # Units, rule 4: counties that a chain of pooling links connects are one
    # unit. The unit is the counties with a row in one connected group.
    root = group_roots(pairs, [*members, *no_row])
    block = pd.DataFrame({"start_census": start, "county_id": members})
    block = block.assign(root=block["county_id"].map(root))
    # Units, rule 5: the unit's id is the lowest standard code among its members
    # that are 1990 counties, else the first county_id among its members. The
    # members are the counties with a row, and they are in sort order here.
    lowest_code = (
        block.assign(code=block["county_id"].map(code_1990))
        .dropna(subset=["code"])
        .groupby("root")["code"]
        .min()
    )
    first_member = block.groupby("root")["county_id"].transform("first")
    block = block.assign(
        unit_id=block["root"].map(lowest_code).fillna(first_member),
        unit_size=block.groupby("root")["county_id"].transform("size"),
    )
    blocks.append(block)
units = pd.concat(blocks, ignore_index=True).assign(
    fips=lambda table: table["county_id"].map(counties.set_index("county_id")["fips"])
)[UNIT_COLUMNS]

# %% 4. Write and report ---------------------------------------------------------------
require(not links.duplicated(LINK_KEY).any(), "a link repeats")
require(
    not units.duplicated(["start_census", "county_id"]).any(),
    "a county has two rows at one start census",
)
os.makedirs(out, exist_ok=True)
links.to_csv(os.path.join(out, "county_links.csv"), index=False, lineterminator="\n")
units.to_csv(os.path.join(out, "county_units.csv"), index=False, lineterminator="\n")
summary = units.groupby("start_census").agg(
    counties=("county_id", "size"),
    units=("unit_id", "nunique"),
    largest_unit=("unit_size", "max"),
)
print(f"{len(events):,} events, {len(behind):,} behind {len(links):,} links")
# With an end census, a county with no row that a pooling link names carried a
# chain. Such a county can pool a few counties more than the panel needs, so
# the counties are listed with the start censuses at which they did.
carried = (
    pd.DataFrame(carriers, columns=["county_id", "start_census"])
    .groupby("county_id")["start_census"]
    .agg(first_start="min", last_start="max")
)
if len(carried):
    print(
        f"{len(carried)} counties have no row inside the panel and carried a "
        "chain of links at some start census. Each pooled the counties that "
        "its links name (first and last start census at which it did):"
    )
    print(carried.to_string())
print(summary.to_string())
print(f"county_links.csv and county_units.csv -> {out}")
