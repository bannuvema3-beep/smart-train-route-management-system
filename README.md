# Smart Train Route Management System

Software Engineering Project-Based Learning (PBL) project.

## Repository contents

- [Project report, cover page, and certificate](Project-Documentation/README.md)
- [PowerPoint presentation](Presentation/Smart_Train_Route_Management_System.pptx) and [slide outline](Presentation/Slides.md)
- [API source](src/app.py): Flask API for station and train queries, status lookup, and admin station/route creation.
- [Database schema and demo data](src/schema.sql): MySQL tables plus clearly labeled sample records.
- [Run instructions](src/README.md): setup, configuration, and endpoint examples.
- [API reference](docs/API.md): request formats, responses, and status codes.
- [Python dependencies](requirements.txt).

## Project scope

The repository contains a Flask REST API and MySQL demo database. The API searches journeys on a single route, compares stored journey durations and fares, and shows stored train status when available. Administrators can create stations and routes. The report and slides describe the proposed frontend and map features. Booking, payment, seat reservation, and timetable management are outside the project scope.

## Data notes

The database contains demonstration records only. The API does not connect to a live railway data provider; configure an approved provider before describing status as live. The original Word documents were not edited.
