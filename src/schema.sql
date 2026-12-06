-- MySQL schema and clearly labeled demo data for the Smart Train Route API.
-- Run once in a local MySQL server: mysql -u root -p < src/schema.sql
CREATE DATABASE IF NOT EXISTS train_route_db;
USE train_route_db;

CREATE TABLE IF NOT EXISTS Station (
    station_id INT AUTO_INCREMENT PRIMARY KEY,
    station_name VARCHAR(120) NOT NULL UNIQUE,
    location VARCHAR(160)
);
CREATE TABLE IF NOT EXISTS Train (
    train_id INT AUTO_INCREMENT PRIMARY KEY,
    train_name VARCHAR(120) NOT NULL,
    train_number VARCHAR(30) NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS Route (
    route_id INT AUTO_INCREMENT PRIMARY KEY,
    train_id INT NOT NULL,
    duration_minutes INT NOT NULL,
    fare_amount DECIMAL(10,2),
    CONSTRAINT fk_route_train FOREIGN KEY (train_id) REFERENCES Train(train_id)
);
CREATE TABLE IF NOT EXISTS RouteStop (
    route_stop_id INT AUTO_INCREMENT PRIMARY KEY,
    route_id INT NOT NULL,
    station_id INT NOT NULL,
    station_order INT NOT NULL,
    distance_km DECIMAL(8,2),
    UNIQUE KEY uq_route_station_order (route_id, station_order),
    CONSTRAINT fk_stop_route FOREIGN KEY (route_id) REFERENCES Route(route_id),
    CONSTRAINT fk_stop_station FOREIGN KEY (station_id) REFERENCES Station(station_id)
);
CREATE TABLE IF NOT EXISTS RunningStatus (
    status_id INT AUTO_INCREMENT PRIMARY KEY,
    train_id INT NOT NULL,
    current_station INT,
    delay_minutes INT NOT NULL DEFAULT 0,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_status_train FOREIGN KEY (train_id) REFERENCES Train(train_id),
    CONSTRAINT fk_status_station FOREIGN KEY (current_station) REFERENCES Station(station_id)
);

-- Demonstration records only. They are not live railway schedules or status.
INSERT IGNORE INTO Station (station_id, station_name, location) VALUES
(1, 'Chennai Central', 'Chennai'),
(2, 'Vijayawada Junction', 'Vijayawada'),
(3, 'Visakhapatnam', 'Visakhapatnam');
INSERT IGNORE INTO Train (train_id, train_name, train_number) VALUES
(1, 'Demo Coastal Express', 'DEMO001');
INSERT IGNORE INTO Route (route_id, train_id, duration_minutes, fare_amount) VALUES
(1, 1, 720, 850.00);
INSERT IGNORE INTO RouteStop (route_stop_id, route_id, station_id, station_order, distance_km) VALUES
(1, 1, 1, 1, 0.00),
(2, 1, 2, 2, 450.00),
(3, 1, 3, 3, 780.00);
INSERT IGNORE INTO RunningStatus (status_id, train_id, current_station, delay_minutes) VALUES
(1, 1, 2, 0);
