The United States now records about 1,350 tornadoes a year, nearly three times as many as in the 1950s, but most of the rise is in weak tornadoes that radar and storm spotters now catch. Fewer are now rated strong: about 32 a year are rated EF3 or higher in the 2020s, against 62 in the 1970s, partly because rating practice has changed. This dataset lists every tornado recorded in the US from 1950 to 2025, about 73,500, with its date, state, rating, deaths, injuries and track, plus counts for each year, from NOAA's Storm Prediction Center.

## What stands out

- **Reported tornadoes nearly tripled**, from about 480 a year in the 1950s to 1,350 in the 2020s, as Doppler radar, more spotters and more people with cameras found tornadoes that once went unrecorded.
- **Half as many are rated strong as in the 1970s.** Tornadoes rated EF3 or stronger averaged 62 a year in the 1970s (50 in the 1950s) and 32 a year in the 2020s; violent ones (EF4 and EF5) fell from 13 to 4 a year. Part of the fall reflects stricter damage surveys: many early ratings were assigned later from records and tend to run high.
- **A 12-year gap between EF5s.** After Moore, Oklahoma, on 20 May 2013, the next EF5 was at Enderlin, North Dakota, on 20 June 2025.
- **2011 was the deadliest year since 1950**: 553 people killed, in a year with six EF5 tornadoes.
- **Texas has the most tornadoes**, about 9,600 since 1950, ahead of Kansas, Oklahoma and Florida.

## Data

- `data/annual.csv`: one row per year, 1950 to 2025: tornadoes reported, those rated EF3 or stronger, EF4 or stronger, and EF5, unrated tornadoes, deaths and injuries.
- `data/tornadoes.csv`: one row per tornado (73,458 rows): date, time (Central Standard Time for almost all), state of touchdown, rating and scale, deaths, injuries, start and end coordinates, track length and width, and how many states it crossed. A tornado that crossed state lines is one row.

Ratings are set from the damage a tornado does, not measured wind, so a strong tornado over open country can be rated low. The Enhanced Fujita (EF) scale replaced the Fujita (F) scale in February 2007; NOAA treats the two as continuous. Mostly since 2016, many tornadoes that hit nothing rateable are left unrated (EF-Unknown), about 200 a year in the 2020s; they are counted in the totals but not in the rating counts. Some 1950-1982 ratings were estimated later (`rating_estimated`). Damage estimates are left out because their units change over the years.

## Source and licence

NOAA National Weather Service, Storm Prediction Center, [Severe Weather Database](https://www.spc.noaa.gov/wcm/) ([1950-2025 actual tornadoes](https://www.spc.noaa.gov/wcm/data/1950-2025_actual_tornadoes.csv); [format description](https://www.spc.noaa.gov/wcm/data/SPC_severe_database_description.pdf)). A work of the US federal government, in the public domain in the United States. Please credit NOAA's Storm Prediction Center.

## Upkeep

Frozen snapshot, retrieved on 19 December 2026. SPC adds each year's tornadoes the following year. The source file is kept in `archive/` with its checksum in `datapackage.json`; `python3 scripts/build.py` rebuilds both CSVs from it.
