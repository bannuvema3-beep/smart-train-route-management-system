# Smart Train Route Management System

Software Engineering Project-Based Learning (PBL) project.

## Repository contents

- [Project-Documentation](Project-Documentation/README.md): original report, cover page, and certificate as unchanged Word files.
- [Presentation](Presentation/Slides.md): PowerPoint presentation and slide outline.
- [API source](src/app.py): Flask API for station and train queries, status lookup, and admin station/route creation.
- [Database schema and demo data](src/schema.sql): MySQL tables plus clearly labeled sample records.
- [Run instructions](src/README.md): setup, configuration, and endpoint examples.
- [API reference](docs/API.md): request formats, responses, and status codes.
- [Python dependencies](requirements.txt).

## Project scope

The proposed system helps passengers search train routes, compare journey duration and fare, and view train status when status data is available. Administrators can maintain station and route information. Booking, payment, seat reservation, and timetable management are outside the documented scope.

## Data notes

The database contains demonstration records only. The API does not connect to a live railway data provider; configure an approved provider before describing status as live. The original Word documents were not edited.
