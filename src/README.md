# Running the Flask API

This project uses Python, Flask, and MySQL. The database script inserts clearly labeled demonstration records; train times, fares, and status are not live railway data.

## 1. Install prerequisites

Install Python 3.10+ and MySQL 8+. Start the MySQL server, then open a terminal at the repository root.

## 2. Create the database

Open MySQL Workbench, open ```src/schema.sql```, and execute the script. Or open the MySQL command line and run ```SOURCE C:/path/to/your/repository/src/schema.sql;``` (replace the path with your actual repository path).

## 3. Install and configure the API (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:DB_HOST="127.0.0.1"
$env:DB_PORT="3306"
$env:DB_USER="root"
$env:DB_PASSWORD="your-local-mysql-password"
$env:DB_NAME="train_route_db"
$env:ADMIN_API_KEY="replace-with-a-private-local-key"
python src/app.py
```

Keep the API key and database password private. Do not commit real credentials to GitHub. The app listens on ```http://127.0.0.1:5000```.

## 4. Try the endpoints

```http
GET http://127.0.0.1:5000/api/health
GET http://127.0.0.1:5000/api/stations
GET http://127.0.0.1:5000/api/trains/search?source=Chennai%20Central&destination=Visakhapatnam
GET http://127.0.0.1:5000/api/trains/1/route
GET http://127.0.0.1:5000/api/trains/1/route?route_id=1
GET http://127.0.0.1:5000/api/trains/1/status
```

Admin endpoints require the ```X-Admin-Key``` header set to the local ```ADMIN_API_KEY``` value. ```POST /api/admin/routes``` accepts JSON with an existing ```train_id```, positive ```duration_minutes```, nonnegative ```fare_amount```, and at least two ordered stops. Each stop has a ```station_id``` and ```distance_km```. A train and all stations must already exist.

The status endpoint reads the sample ```RunningStatus``` table. Connect an approved railway data provider before presenting its values as live status.

See the [API reference](../docs/API.md) for response formats and error codes.
