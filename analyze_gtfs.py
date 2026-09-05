import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DATA_DIR = BASE_DIR / "Data" / "processed"

routes = pd.read_csv(PROCESSED_DATA_DIR / "routes_cleaned.csv")
trips = pd.read_csv(PROCESSED_DATA_DIR / "trips_cleaned.csv")
stops = pd.read_csv(PROCESSED_DATA_DIR / "stops_cleaned.csv")
stop_times = pd.read_csv(PROCESSED_DATA_DIR / "stop_times_cleaned.csv")

print("Routes:", routes.shape)
print("Trips:", trips.shape)
print("Stops:", stops.shape)
print("Stop Times:", stop_times.shape)


trips_with_routes = trips.merge(routes, on="route_id", how="left")

print("\nTrips with Routes:")
print(trips_with_routes.head())
print(trips_with_routes.shape)

route_trip_counts = (
    trips_with_routes
    .groupby(
        ["route_type", "route_short_name", "route_long_name"]
    )
    .size()
    .reset_index(name="scheduled_trips")
    .sort_values("scheduled_trips", ascending=False)
)

print("\nTop Routes by Scheduled Trips:")
print(route_trip_counts.head(10))

rail_routes = route_trip_counts[
    route_trip_counts["route_type"] == 1
]

bus_routes = route_trip_counts[
    route_trip_counts["route_type"] == 3
]

print("\nTop Rail Routes:")
print(rail_routes.head(10))

print("\nTop Bus Routes:")
print(bus_routes.head(10))

stop_times_with_routes = stop_times.merge(
    trips_with_routes[
        ["trip_id", "route_short_name", "route_long_name", "route_type"]
    ],
    on="trip_id",
    how="left"
)

print("\nStop Times with Routes:")
print(stop_times_with_routes.shape)
print(stop_times_with_routes.head())

route_stop_activity = (
    stop_times_with_routes
    .groupby(
        ["route_type", "route_short_name", "route_long_name"]
    )
    .size()
    .reset_index(name="scheduled_activities")
    .sort_values("scheduled_activities", ascending=False)
)

print("\nTop Routes by Scheduled Stop Activity:")
print(route_stop_activity.head(10))

route_service_summary = route_trip_counts.merge(
    route_stop_activity,
    on=["route_type", "route_short_name", "route_long_name"]
)

route_service_summary["avg_stops_per_trip"] = (
    route_service_summary["scheduled_activities"]
    / route_service_summary["scheduled_trips"]
)

route_service_summary = route_service_summary.sort_values(
    "avg_stops_per_trip",
    ascending=False
)

print("\nRoutes by Average Stops per Trip:")
print(route_service_summary.head(10))

stop_activity = (
    stop_times_with_routes
    .groupby("stop_id")
    .size()
    .reset_index(name="scheduled_stop_events")
    .sort_values("scheduled_stop_events", ascending=False)
)

stop_activity = stop_activity.merge(
    stops[["stop_id", "stop_name"]],
    on="stop_id",
    how="left"
)

print("\nMost Frequently Served Stops:")
print(stop_activity.head(10))

stop_route_summary = (
    stop_times_with_routes
    .groupby("stop_id")
    .agg(
        scheduled_stop_events=("trip_id", "size"),
        unique_routes=("route_short_name", "nunique")
    )
    .reset_index()
)

stop_route_summary = stop_route_summary.merge(
    stops[["stop_id", "stop_name"]],
    on="stop_id",
    how="left"
)

stop_route_summary = stop_route_summary.sort_values(
    ["unique_routes", "scheduled_stop_events"],
    ascending=[False, False]
)

print("\nStops Served by the Most Routes:")
print(stop_route_summary.head(10))

print("\nStop Columns:")
print(stops.columns.tolist())

print("\nParent Station Check:")
print("Stops with parent stations:", stops["parent_station"].notna().sum())
print("Stops without parent stations:", stops["parent_station"].isna().sum())

print("\nSample Stops with Parent Stations:")
print(
    stops[
        stops["parent_station"].notna()
    ][["stop_id", "stop_name", "parent_station"]].head(10)
)

# CREATE A STATION ID
stops["station_id"] = stops["parent_station"].fillna(stops["stop_id"])

# MERGE STATION IDS INTO STOP TIMES
stop_times_with_stations = stop_times_with_routes.merge(
    stops[["stop_id", "station_id"]],
    on="stop_id",
    how="left"
)

# BUILD A LOOKUP FOR STATION NAMES
station_names = stops[
    ["stop_id", "stop_name"]
].rename(
    columns={
        "stop_id": "station_id",
        "stop_name": "station_name"
    }
)

# SUMMARIZE ACTIVITY BY PHYSICAL STATION
station_summary = (
    stop_times_with_stations
    .groupby("station_id")
    .agg(
        scheduled_stop_events=("trip_id", "size"),
        unique_routes=("route_short_name", "nunique")
    )
    .reset_index()
)

station_summary = station_summary.merge(
    station_names,
    on="station_id",
    how="left"
)

station_summary = station_summary.sort_values(
    ["unique_routes", "scheduled_stop_events"],
    ascending=[False, False]
)

print("\nTop MARTA Stations / Hubs:")
print(station_summary.head(15))

route_stop_coverage = (
    stop_times_with_routes
    .groupby(
        ["route_type", "route_short_name", "route_long_name"]
    )
    .agg(
        unique_stops=("stop_id", "nunique")
    )
    .reset_index()
    .sort_values("unique_stops", ascending=False)
)

print("\nRoutes Serving the Most Unique Stops:")
print(route_stop_coverage.head(10))

OUTPUT_DIR = BASE_DIR / "Data" / "analysis"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

route_service_summary.to_csv(
    OUTPUT_DIR / "route_service_summary.csv",
    index=False
)

route_stop_coverage.to_csv(
    OUTPUT_DIR / "route_stop_coverage.csv",
    index=False
)

station_summary.to_csv(
    OUTPUT_DIR / "station_summary.csv",
    index=False
)

stop_route_summary.to_csv(
    OUTPUT_DIR / "stop_connectivity_summary.csv",
    index=False
)

print("\nAnalysis tables exported successfully.")