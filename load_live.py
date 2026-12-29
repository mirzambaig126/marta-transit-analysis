import glob 
import sqlite3
import zipfile
import pandas as pd

pd.set_option("display.width", 200, "display.max_columns", None)

files = sorted(glob.glob("live_data/*.csv"))
tables = [pd.read_csv(f) for f in files]
delays = pd.concat(tables, ignore_index=True)

db = sqlite3.connect("marta_cloud.db")
delays.to_sql("delays", db, if_exists="replace", index=False)

routes = pd.read_csv("routes.txt")
routes.to_sql("routes", db, if_exists="replace", index=False)

stops = pd.read_csv("stops.txt")
stops.to_sql("stops", db, if_exists="replace", index=False)

# Match live stop IDs to the schedule's stop IDs
gtfs = zipfile.ZipFile("marta_gtfs.zip")
schedule = pd.read_csv(gtfs.open("stop_times.txt"), usecols=["trip_id", "stop_id", "stop_sequence"])

live = delays.dropna(subset=["stop_sequence"])
matched = live.merge(schedule, on=["trip_id", "stop_sequence"], suffixes=("_live", "_schedule"))

stop_map = matched[["stop_id_live", "stop_id_schedule"]].drop_duplicates("stop_id_live")
stop_map.to_sql("stop_map", db, if_exists="replace", index=False)



trip_query = """
CREATE TABLE trip_delays AS
SELECT
start_date,
trip_id,
route_id,
AVG(delay_seconds) AS trip_delay,
MIN(collected_at) AS first_seen
FROM delays
WHERE expected_time BETWEEN collected_at - 60 AND collected_at + 300
AND delay_seconds BETWEEN -1800 AND 3600
GROUP BY start_date, trip_id, route_id
"""
db.execute("DROP TABLE IF EXISTS trip_delays")
db.execute(trip_query)

query = """
SELECT
COUNT(*) AS trips,
ROUND(AVG(trip_delay) / 60.0, 1) AS avg_min_late,
ROUND(100.0 * SUM(trip_delay > 300) / COUNT(*), 1) AS pct_late
FROM trip_delays
"""

route_query = """
SELECT
routes.route_short_name AS route,
routes.route_long_name AS name,
COUNT(*) AS trips,
ROUND(AVG(trip_delay) / 60.0, 1) AS avg_min_late,
ROUND(100.0 * SUM(trip_delay > 300) / COUNT(*), 1) AS pct_late
FROM trip_delays
LEFT JOIN routes ON trip_delays.route_id = routes.route_id
GROUP BY trip_delays.route_id
HAVING COUNT(*) >= 10
ORDER BY pct_late DESC
LIMIT 10
"""

stop_table = """
CREATE TABLE stop_delays AS
SELECT
start_date,
trip_id,
stop_id,
AVG(delay_seconds) AS stop_delay
FROM delays
WHERE expected_time BETWEEN collected_at - 60 AND collected_at + 300
AND delay_seconds BETWEEN -1800 AND 3600
GROUP BY start_date, trip_id, stop_id
"""
db.execute("DROP TABLE IF EXISTS stop_delays")
db.execute(stop_table)

stop_query = """
SELECT
stops.stop_name AS stop,
COUNT(*) AS trips,
ROUND(AVG(stop_delay) / 60.0, 1) AS avg_min_late,
ROUND(100.0 * SUM(stop_delay > 300) / COUNT(*), 1) AS pct_late
FROM stop_delays
LEFT JOIN stop_map ON stop_delays.stop_id = stop_map.stop_id_live
LEFT JOIN stops ON stops.stop_id = COALESCE(stop_map.stop_id_schedule, stop_delays.stop_id)
GROUP BY COALESCE(stop_map.stop_id_schedule, stop_delays.stop_id)
HAVING COUNT(*) >= 10
ORDER BY pct_late DESC
LIMIT 10
"""

print("Files:", len(files), "Rows:", len(delays))

hour_query = """
SELECT
strftime('%H', first_seen, 'unixepoch', '-5 hours') AS hour,
COUNT(*) AS trips,
ROUND(AVG(trip_delay) / 60.0, 1) AS avg_min_late,
ROUND(100.0 * SUM(trip_delay > 300) / COUNT(*), 1) AS pct_late
FROM trip_delays
GROUP BY hour
ORDER BY hour
"""

print(pd.read_sql(query, db))
print(pd.read_sql(route_query, db))
print(pd.read_sql(hour_query, db))
print(pd.read_sql(stop_query, db))

export_query = """
SELECT
service_date,
CASE
    WHEN service_date IN ('2026-12-25', '2027-01-01') THEN 'Holiday'
    WHEN strftime('%w', service_date) IN ('0', '6') THEN 'Weekend'
    ELSE 'Weekday'
END AS day_type,
CAST(strftime('%H', first_seen, 'unixepoch', '-5 hours') AS INTEGER) AS hour,
routes.route_short_name AS route,
routes.route_long_name AS route_name,
trip_id,
ROUND(trip_delay / 60.0, 2) AS minutes_late,
trip_delay > 300 AS is_late
FROM (
    SELECT *,
    substr(start_date, 1, 4) || '-' || substr(start_date, 5, 2) || '-' || substr(start_date, 7, 2) AS service_date
    FROM trip_delays
)
LEFT JOIN routes USING (route_id)
"""

trips = pd.read_sql(export_query, db)
trips.to_csv("trips_for_tableau.csv", index=False)
print("Exported", len(trips), "trips")
print(trips.groupby("day_type")["is_late"].agg(["count", "mean"]).round(3))

db.close()