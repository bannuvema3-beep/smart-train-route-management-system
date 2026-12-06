# Smart Train Route Management System

A Software Engineering PBL project for finding trains between two stations. The API lets you look up a train’s stops, compare journey times and fares, and see the latest status saved in the demo database.

## Repository contents

- [Project report, cover page, and certificate](Project-Documentation/README.md)
- [PowerPoint presentation](Presentation/Smart_Train_Route_Management_System.pptx) and [slide outline](Presentation/Slides.md)
- [API source](src/app.py): Flask API for station and train queries, status lookup, and admin station/route creation.
- [Database schema and demo data](src/schema.sql): MySQL tables plus clearly labeled sample records.
- [Run instructions](src/README.md): setup, configuration, and endpoint examples.
- [API reference](docs/API.md): request formats, responses, and status codes.
- [Python dependencies](requirements.txt).

## Try it locally

Follow the [setup guide](src/README.md) to start Flask and load the sample data into MySQL. Try searching from Chennai Central to Visakhapatnam. The sample database includes one train for that journey, the Demo Coastal Express.

## What the prototype covers

Search covers trips on a single route. Administrators can add stations and routes. Train times, fares, and status come from sample records. The report and slides describe the planned frontend and map features. Booking, payments, seat reservations, and timetable management are outside the project scope.
