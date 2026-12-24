# Melbourne goes home

At 5:15 pm on Tuesday 22 December 2026 the timetable has **284** trams, buses and trains running within 3.2 km of the middle of Melbourne. At 9:01 pm, twenty minutes after sunset, **109**. By 1:18 am, none. The last out is a route 16 tram to Kew, at 1:17 am.

**The showcase, with the video:** [getplotlay.com/showcase/melbourne-at-dusk](https://www.getplotlay.com/showcase/melbourne-at-dusk/)

![Central Melbourne after sunset in Plotlay's 3D view: tram lights along Swanston Street, trains beside the Yarra](visuals/over-the-yarra.jpg)

## Through the evening

| | Trams | Buses | Trains | Total |
|---|---:|---:|---:|---:|
| 5:15 pm | 172 | 94 | 18 | 284 |
| 6 pm | 155 | 88 | 17 | 260 |
| 7 pm | 115 | 59 | 14 | 188 |
| 8 pm | 85 | 42 | 9 | 136 |
| 9 pm | 73 | 35 | 10 | 118 |
| 10 pm | 58 | 17 | 9 | 84 |
| 11 pm | 48 | 14 | 8 | 70 |
| Midnight | 42 | 11 | 8 | 61 |
| 1 am | 8 | 0 | 0 | 8 |
| 1:30 am | 0 | 0 | 0 | 0 |

Vehicles in tunnels (mostly trains in the City Loop) are left out here and counted in a column of their own. The most at any five minutes was 289, at 5:35 pm.

## Swanston Street

**1,413 trams** are scheduled along Swanston Street that day, 707 north and 706 south, counted where they pass a line across the street between Collins and Bourke streets.

| Route | 1 | 3 | 5 | 6 | 16 | 64 | 67 | 72 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Trams | 224 | 168 | 172 | 205 | 172 | 132 | 168 | 172 |

![The city from overhead just after midnight, the last trams still out](visuals/overhead.jpg)

## Files

| File | What |
|---|---|
| `data/running.csv` | The count every five minutes from 5 pm to 1:30 am, by kind, with those in tunnels apart |
| `data/swanston_street.csv` | All 1,413 trams along Swanston Street: when, which route, which way |
| `data/python_check.txt` | What the Python check printed |
| `python/check.py` | Counts it all again from the timetable, without Plotlay |
| `powerbi/README.md` | A Power BI guide |

## Check it yourself

```
python3 python/check.py gtfs.zip
```

It needs only Python 3 and Transport Victoria's GTFS Schedule file (about 290 MB) from [opendata.transport.vic.gov.au](https://opendata.transport.vic.gov.au/). The file covers 30 days ahead, so for this date you need one published in December 2026. It takes a few minutes.

The script places each vehicle in a straight line between its stops. Plotlay follows the route's drawn line. The two agree on every Swanston Street tram, and closely on trams and buses near the centre. The script's train numbers are higher because it counts the trains in tunnels.

## Read it carefully

- The timetable, not what ran. A late tram counts where it should have been.
- A vehicle counts from its first departure to its last arrival, moving or waiting at a stop.
- The middle is 37.8134 S, 144.9637 E, and 3.2 km is measured in a straight line.
- Trips in the timetable, not vehicles or passengers. One tram makes several trips a day.
- A Tuesday three days before Christmas. Friday and Saturday nights run later.

## Licence and credits

Code MIT, data CC BY 4.0. Timetable: Transport Victoria, GTFS Schedule, CC BY 4.0. Pictures: City of Melbourne building footprints, CC BY 4.0, and © OpenStreetMap contributors, ODbL. See `NOTICE`.
