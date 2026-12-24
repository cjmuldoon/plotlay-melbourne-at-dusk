# Melbourne goes home, in Power BI

Two tables, both in `data/`:

- `running.csv`: a row every five minutes, with trams, buses, trains, their total and those in tunnels. `minute` counts from midnight at the start of 22 December, so 1 am is 1500.
- `swanston_street.csv`: a row for each tram along Swanston Street.

## Load them

1. **Get data, Text/CSV**, and pick each file.
2. In `running`, sort `clock` by `minute` (**Column tools, Sort by column**), or the hours after midnight come first.
3. A **Stacked area chart** of `clock` against `trams`, `buses` and `trains` shows the city emptying.
4. For Swanston Street, add a column `Hour = INT ( swanston_street[seconds_after_midnight] / 3600 )` and a **Stacked column chart** of `Hour` by `direction`.

## Measures

```
Most running = MAX ( running[total] )
Swanston Street trams = COUNTROWS ( swanston_street )
```

With no filter, `Most running` reads 289 and `Swanston Street trams` 1,413.
