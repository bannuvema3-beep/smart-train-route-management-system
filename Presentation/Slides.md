# Smart Train Route Management System

**Software Engineering Project-Based Learning**

This 13-slide presentation outline is based on the supplied project report. An editable visual deck is available at [ChatGPT presentation workspace](https://chatgpt.com/space/page_19609ea73be481918da1cff2d19200ec).

## 1. Smart Train Route Management System
Train search, route comparison, and travel information.

## 2. The project helps passengers compare train options
Passengers may need to check multiple sources for train, route, fare, and running updates. The system aims to show matching trains between two stations and help users identify a suitable journey. Stakeholders: passengers/users, system administrator, and railway information providers.

## 3. Passenger tasks and administrator tools
Passengers choose stations, view trains and intermediate stops, compare duration and available fares, and check status when data exists. Administrators maintain station, train, and route records with access controls.

## 4. Project scope
Included: station selection, train search, route stops, duration/fare comparison, fastest and budget-friendly recommendations, conditional status display, and basic station/route administration. Excluded: ticketing, payments, reservations, and timetable management.

## 5. Search flow
1. Enter source and destination.
2. Search train and route records.
3. Show trains and intermediate stations.
4. Compare time, fare, and available status.
5. Highlight suitable choices.
6. Open a result to review its route and latest status available.

## 6. Proposed web stack
Frontend: HTML, CSS, JavaScript. Backend: Python Flask. Database: MySQL. Map display: Leaflet.js and OpenStreetMap. These are proposed technologies in the report. Live status requires an approved, reliable data connection.

## 7. Core data model
- **Station:** stationId, stationName, location
- **Train:** trainId, trainName, trainNumber
- **Route:** routeId, source, destination
- **RouteStop:** stopId, stationOrder, distance
- **RunningStatus:** currentStation, delayMinutes, updatedAt

## 8. Project modules
Station management, route management, train search, route comparison, recommendations, running status, and administrator management.

## 9. Proposed starter API
`GET /api/stations`; `GET /api/trains/search`; `GET /api/trains/{trainId}/route`; `GET /api/trains/{trainId}/status`; `POST /api/admin/stations`; `POST /api/admin/routes`. These are project starter endpoints, not live railway services. The report does not define a best-overall scoring formula.

## 10. Eight-week plan and risks
Requirements (1 week), planning (1), modeling and design (1), construction (3), testing (1), deployment and documentation (1). Risks include incorrect station/route data, no live feed, comparison errors, data loss, and unauthorized administration.

## 11. Deployment sequence
Complete the application and configure MySQL; connect the frontend to Flask; load station, route, and train records; test search and administrator functions; connect an authorized status source if available; deploy and demonstrate the tested prototype.

## 12. Expected outcome and decisions
Users enter two stations, review connecting trains and stops, compare stored duration/fare, and inspect status when supplied. The team still needs to define the best-overall rule, confirm schema/admin controls, and identify an authorized status source.

## 13. References
The visual deck cites the report’s reference list: Flask documentation, MySQL documentation, Leaflet, OpenStreetMap, and National Train Enquiry System. The report is the source of project requirements and technology choices.
