import sqlite3
import time
import requests
from google.transit import gtfs_realtime_pb2

URL = "https://gtfs-rt.itsmarta.com/TMGTFSRealTimeWebService/tripupdate/tripupdates.pb"

# Open the database and create the table if needed
db = sqlite3.connect("Data/marta_live.db")
db.execute("""
    CREATE TABLE IF NOT EXISTS delays (
        collected_at INTEGER,
        trip_id TEXT,
        start_date TEXT,
        route_id TEXT,
        stop_id TEXT,
        scheduled_time INTEGER,
        expected_time INTEGER,
        delay_seconds INTEGER
        delay_seconds INTEGER,
        stop_sequence INTEGER
    )
""")

# Download and decode, same as before
response = requests.get(URL, timeout=30)
response.raise_for_status()
feed = gtfs_realtime_pb2.FeedMessage()
feed.ParseFromString(response.content)

now = int(time.time())
saved = 0

for entity in feed.entity:
    trip = entity.trip_update
    if len(trip.stop_time_update) == 0:
        continue

    stop = trip.stop_time_update[0]
    if stop.HasField("arrival"):
        event = stop.arrival
    else:
        event = stop.departure

    if event.time == 0 or event.scheduled_time == 0:
        continue

    delay = event.time - event.scheduled_time
    db.execute(
         "INSERT INTO delays VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (now, trip.trip.trip_id, trip.trip.start_date, trip.trip.route_id,
        stop.stop_id, event.scheduled_time, event.time, delay, stop.stop_sequence)
    )
    saved += 1

db.commit()
db.close()
print("Saved", saved, "rows")
