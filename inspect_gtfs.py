import pandas as pd
from pathlib import Path 

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "Data" / "raw"

routes = pd.read_csv(RAW_DATA_DIR / "routes.txt")

print(routes.head())

print("\nNumber of routes:", len(routes))
print("\nColumns:")
print(routes.columns.tolist())

trips = pd.read_csv(RAW_DATA_DIR / "trips.txt")
stops = pd.read_csv(RAW_DATA_DIR / "stops.txt")
stop_times = pd.read_csv(RAW_DATA_DIR / "stop_times.txt")

trips = pd.read_csv(RAW_DATA_DIR / "trips.txt")
stops = pd.read_csv(RAW_DATA_DIR / "stops.txt")
stop_times = pd.read_csv(RAW_DATA_DIR / "stop_times.txt")

print("\nNumber of trips:", len(trips))
print("\nNumber of stops:", len(stops))
print("\nNumber of stop times:", len(stop_times))

print("\nMissing values in routes:")
print(routes.isnull().sum())

print("\nMissing values in trips:")
print(trips.isnull().sum())

print("\nMissing values in stops:")
print(stops.isnull().sum())

print("\nMissing values in stop_times:")
print(stop_times.isnull().sum())

print("\nRoutes data types:")
print(routes.dtypes)

print("\nTrips data types:")
print(trips.dtypes)

print("\nStops data types:")
print(stops.dtypes)

print("\nStop times data types:")
print(stop_times.dtypes)