"""Counts Melbourne's trams, trains and buses near the city centre through one night, straight from the timetable, with
nothing but Python's own library. An independent check of data/running.csv and data/swanston_street.csv.

    python3 python/check.py gtfs.zip        (Transport Victoria's GTFS Schedule file: see README.md)

A vehicle is running from its first departure to its last arrival. Between two stops it is placed in a straight line, by
time. Plotlay follows the route's drawn line instead, and leaves out vehicles in tunnels; this counts them, so its train
numbers are higher."""
import csv, datetime as dt, io, math, sys, zipfile
from collections import Counter, defaultdict

DAY = dt.date(2026, 12, 22)
CENTRE, RADIUS = (-37.8134, 144.9637), 3200
PARTS = {'2': 'trains', '3': 'trams', '4': 'buses'}
# a line across Swanston Street half way between Collins and Bourke streets
GATE = (-37.81475, 144.96615)
M_LAT, M_LNG = 111132, 87950


def secs(t): h, m, s = t.split(':'); return int(h) * 3600 + int(m) * 60 + int(s)
def metres(a, b): return math.hypot((a[0] - b[0]) * M_LAT, (a[1] - b[1]) * M_LNG)
def rows(z, name):
    with z.open(name) as f: yield from csv.DictReader(io.TextIOWrapper(f, 'utf-8-sig'))


def services(z, day):
    on = set()
    for r in rows(z, 'calendar.txt'):
        if r['start_date'] <= f'{day:%Y%m%d}' <= r['end_date'] and r[f'{day:%A}'.lower()] == '1': on.add(r['service_id'])
    for r in rows(z, 'calendar_dates.txt'):
        if r['date'] == f'{day:%Y%m%d}': (on.add if r['exception_type'] == '1' else on.discard)(r['service_id'])
    return on


def read(outer, part):
    z = zipfile.ZipFile(io.BytesIO(outer.read(f'{part}/google_transit.zip')))
    on = services(z, DAY); route = {r['route_id']: r['route_short_name'] for r in rows(z, 'routes.txt')}
    trip = {r['trip_id']: route[r['route_id']] for r in rows(z, 'trips.txt') if r['service_id'] in on}
    stop = {r['stop_id']: (float(r['stop_lat']), float(r['stop_lon'])) for r in rows(z, 'stops.txt')}
    times = defaultdict(list)
    for r in rows(z, 'stop_times.txt'):
        if r['trip_id'] in trip: times[r['trip_id']].append((int(r['stop_sequence']), secs(r['arrival_time']), secs(r['departure_time']), stop[r['stop_id']]))
    for v in times.values(): v.sort()
    return trip, times


def place(v, t):
    if not v[0][2] <= t <= v[-1][1]: return None
    for a, b in zip(v, v[1:]):
        if t <= a[2]: return a[3]
        if t < b[1]: f = (t - a[2]) / (b[1] - a[2]); return tuple(a[3][i] + (b[3][i] - a[3][i]) * f for i in (0, 1))
    return v[-1][3]


def crosses(v):
    """The trip runs along Swanston Street through the gate: two stops in a row either side of it, both close to the street."""
    u = (0.919, -0.395)                                  # along the street, north
    def along(p): x, y = (p[1] - GATE[1]) * M_LNG, (p[0] - GATE[0]) * M_LAT; return y * u[0] + x * u[1], abs(x * u[0] - y * u[1])
    for a, b in zip(v, v[1:]):
        (sa, da), (sb, db) = along(a[3]), along(b[3])
        if sa * sb <= 0 and sa != sb and max(da, db) < 45 and max(abs(sa), abs(sb)) < 600: return True
    return False


if __name__ == '__main__':
    outer = zipfile.ZipFile(sys.argv[1]); at = [f'{h:02d}:{m:02d}' for h in range(17, 26) for m in (0, 15, 30, 45)] + ['21:01', '25:17', '25:18']; count = {t: Counter() for t in at}
    for part, name in PARTS.items():
        trip, times = read(outer, part); lo = 0
        for t in at:
            s = secs(t + ':12' if t == '21:01' else t + ':00')
            for v in times.values():
                p = place(v, s)
                if p and metres(p, CENTRE) <= RADIUS: count[t][name] += 1
        if part == '3':
            by = Counter(trip[k] for k, v in times.items() if crosses(v)); print(f'Trams along Swanston Street that day: {sum(by.values()):,}', dict(sorted(by.items(), key=lambda x: int(x[0]))))
    print('time   trams buses trains')
    for t in sorted(at): c = count[t]; print(f"{t}  {c['trams']:5} {c['buses']:5} {c['trains']:5}")
