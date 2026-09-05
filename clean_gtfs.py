import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "Data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "Data" / "processed"

# ROUTES
routes = pd.read_csv(
    RAW_DATA_DIR / "routes.txt",
    dtype={
        "route_id": "string",
        "agency_id": "string",
        "route_short_name": "string",
        "route_long_name": "string",
        "route_desc": "string",
        "route_url": "string",
        "route_color": "string",
        "route_text_color": "string"
    }
)
routes = routes.drop(columns=["route_desc"])

print(routes.head())
print(routes.dtypes)

routes.to_csv(
    PROCESSED_DATA_DIR / "routes_cleaned.csv", 
    index=False
)


#TRIPS
trips = pd.read_csv(
    RAW_DATA_DIR / "trips.txt",
    dtype={
        "route_id": "string",
        "service_id": "string",
        "trip_id": "string",
        "trip_headsign": "string",
        "direction_id": "Int64",
        "block_id": "string",
        "shape_id": "string",
        "wheelchair_accessible": "Int64",
        "bikes_allowed": "Int64"

    }
)

trips = trips.drop(columns=["trip_short_name"])

print("\nTrips:")
print(trips.head())
print(trips.dtypes)

trips.to_csv(
    PROCESSED_DATA_DIR / "trips_cleaned.csv", 
    index=False
)

# STOPS
stops = pd.read_csv(
    RAW_DATA_DIR / "stops.txt",
    dtype={
        "stop_id": "string",
        "stop_code": "string",
        "stop_name": "string",
        "stop_desc": "string",
        "zone_id": "string",
        "stop_url": "string",
        "parent_station": "string",
        "stop_timezone": "string",
    }
)



stops = stops.drop(
    columns =[
        "stop_url",
        "stop_timezone",
        "location_type",
    ]
)

print("\nStops:")
print(stops.head())
print(stops.dtypes)

stops.to_csv(
    PROCESSED_DATA_DIR / "stops_cleaned.csv", 
    index=False
)

#STOP TIMES
stop_times = pd.read_csv(
    RAW_DATA_DIR / "stop_times.txt",
    dtype={
        "trip_id": "string",
        "arrival_time": "string",
        "departure_time": "string",
        "stop_id": "string",
        "stop_headsign": "string"
    }
)

print("\nStop Times:")
print(stop_times.head())
print(stop_times.dtypes)

stop_times.to_csv(
    PROCESSED_DATA_DIR / "stop_times_cleaned.csv", 
    index=False
)
