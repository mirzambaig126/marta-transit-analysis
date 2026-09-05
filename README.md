# marta-transit-analysis
Python and Tableau analysis of MARTA GTFS data exploring scheduled trips, stop activity, route coverage, and station connectivity across Atlanta’s transit network, with cleaned datasets and summary metrics for portfolio analysis.

# MARTA Scheduled Service Analysis

## Overview

This project analyzes MARTA GTFS schedule data to evaluate scheduled service patterns across routes, stops, and stations in the Atlanta transit network.

Using Python and pandas, I cleaned and joined route, trip, stop, and stop-time data, then calculated metrics related to scheduled trips, scheduled stop activity, route coverage, and station connectivity. I then built a Tableau dashboard to visualize the most important findings.

> Note: This project analyzes scheduled GTFS service and does not represent actual passenger ridership or observed on-time performance.

---

## Objectives

The project was designed to answer questions such as:

- Which MARTA routes receive the most scheduled service?
- Which routes generate the most scheduled stop activity?
- Which routes serve the greatest number of unique stops?
- Which stations are the most connected across the network?
- How do bus and rail service patterns compare?

---

## Dataset

The project uses MARTA GTFS schedule data, including:

- `routes`
- `trips`
- `stops`
- `stop_times`

The source GTFS files were cleaned and transformed locally before analysis.

Because some raw and intermediate files are large, they are not included in this repository.

---

## Tools Used

- Python
- pandas
- Tableau Public
- Excel
- GitHub
- GTFS transit data

---

## Project Workflow

### 1. Data Inspection

I first inspected the MARTA GTFS files to understand their structure, row counts, column names, and relationships.

Key dataset sizes included:

- Routes: 86
- Trips: 45,367
- Stops: 7,055
- Stop-time records: 2,076,118

### 2. Data Cleaning

Using Python and pandas, I:

- loaded the GTFS files
- standardized and cleaned fields
- joined trips with route information
- merged stop-time records with route and stop data
- separated bus and rail service
- identified parent stations for station-level analysis

### 3. Analysis

I calculated several service metrics, including:

- scheduled trips by route
- scheduled stop activity by route
- average stops per trip
- unique stops served by route
- frequently served stops
- number of unique routes serving each station
- station-level scheduled stop events

### 4. Visualization

I created a Tableau dashboard with four main views:

- Top 10 MARTA Routes by Scheduled Trips
- Top 10 MARTA Routes by Scheduled Stop Activity
- Top 10 MARTA Routes by Unique Stops Served
- Top 10 MARTA Stations by Route Connectivity

---

## Key Findings

- The Blue Line had the highest number of scheduled trips with **1,292**
- Route 15 had the highest scheduled stop activity with **80,980**
- Route 3 served the most unique stops with **191**
- College Park Station was the most connected station with **12 unique routes**

Other notable findings included:

- Route 2 had **1,286 scheduled trips**
- Rapid A had **1,130 scheduled trips**
- Five Points Station was served by **10 unique routes**
- Hamilton E Holmes Station was served by **9 unique routes**

---

## Dashboard

The Tableau dashboard summarizes scheduled service patterns across the MARTA network.

The dashboard focuses on:

- route service volume
- stop activity
- service coverage
- station connectivity

Dashboard file included in this repository:

`marta_transit_dashboard.twbx`

A Tableau Public link can be added here after publishing.
https://public.tableau.com/app/profile/mirza.baig4819/viz/marta_transit_dashboard/MARTADashboard?publish=yes
<img width="1876" height="781" alt="Screenshot 2026-09-05 at 2 47 07 PM" src="https://github.com/user-attachments/assets/9dcdccf4-1f12-4326-b4f3-2576791745c9" />
