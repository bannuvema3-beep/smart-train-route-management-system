# API Reference

The Flask API defaults to `http://127.0.0.1:5000`. Follow the [setup instructions](../src/README.md) to load the MySQL demo data and start the server.

| Request | Successful response |
| --- | --- |
| `GET /api/health` | `200` with `status: "ok"` when the HTTP server is running. |
| `GET /api/stations?q=Chennai` | `200` with an `items` array of stations, sorted by name. Omit `q` to list all stations. Each station has `station_id`, `station_name`, and `location`. |
| `GET /api/trains/search?source=Chennai%20Central&destination=Visakhapatnam` | `200` with matching routes in `items` and the fastest and lowest-fare train IDs in `recommendations`. Search uses station names and matches forward travel on one route. No matches produces an empty `items` array. |
| `GET /api/trains/1/route` | `200` with `train_id` and an ordered `stops` array. The default is the train’s lowest route ID. Use `?route_id=2` to select a route ID from search results. An unknown train or a route outside that train returns empty `stops`. |
| `GET /api/trains/1/status` | `200` with `available` and the latest stored demo status when available. |
| `POST /api/admin/stations` | `201` with `station_id` and `station_name`. |
| `POST /api/admin/routes` | `201` with `route_id`, `train_id`, and `stops_created`. |

Both POST requests require `Content-Type: application/json` and an `X-Admin-Key` header matching the configured `ADMIN_API_KEY`.

Station request body

```json
{"station_name": "Market Street", "location": "Chennai"}
```

Route request body

```json
{
  "train_id": 1,
  "duration_minutes": 120,
  "fare_amount": 250,
  "stops": [
    {"station_id": 1, "distance_km": 0},
    {"station_id": 2, "distance_km": 450}
  ]
}
```

The route must reference an existing train and at least two distinct existing stations. Stops appear in the order supplied. Duration must be positive. Fare and distances must be nonnegative.

| Status | Condition |
| --- | --- |
| `400` | Missing or identical search station names, invalid `route_id`, missing station name, or invalid route input. |
| `401` | Missing or incorrect admin key. |
| `404` | Unknown endpoint or unknown train or station in a route creation request. |
| `503` | Database operation failed. |
