CREATE DATABASE the_garage;
USE the_garage;

CREATE TABLE users (
    user_id VARCHAR(20) PRIMARY KEY,
    user_type VARCHAR(20) NOT NULL,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL UNIQUE,
    email VARCHAR(120) NOT NULL UNIQUE,
    place VARCHAR(100) NOT NULL,
    password VARCHAR(100) NOT NULL
);

CREATE TABLE cars (
    car_id VARCHAR(20) PRIMARY KEY,
    brand VARCHAR(50) NOT NULL,
    model VARCHAR(80) NOT NULL,
    category VARCHAR(30) NOT NULL,
    year INT NOT NULL,
    price INT NOT NULL,
    price_range VARCHAR(30) NOT NULL,
    fuel_type VARCHAR(20) NOT NULL,
    mileage_kmpl DECIMAL(5,2) NULL,
    range_km INT NULL,
    transmission VARCHAR(20) NOT NULL,
    rent_per_day INT NOT NULL,
    quantity INT NOT NULL,
    stock_status VARCHAR(20) NOT NULL
);

CREATE TABLE transactions (
    txn_id VARCHAR(20) PRIMARY KEY,
    car_id VARCHAR(20) NOT NULL,
    user_id VARCHAR(20) NOT NULL,
    type_of_transaction VARCHAR(20) NOT NULL,
    txn_date DATE NOT NULL,
    price INT NOT NULL,
    days INT NULL,
    payment_mode VARCHAR(30) NOT NULL,
    payment_status VARCHAR(20) NOT NULL,
    payment_ref VARCHAR(50) NULL,
    FOREIGN KEY (car_id) REFERENCES cars(car_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

Sample Records:

INSERT INTO users (user_id, user_type, name, phone, email, place, password)
VALUES ('A_1', 'Admin', 'Admin User', '9876543210', 'admin@thegarage', 'PQR City', 'Garage@2026');
INSERT INTO users (user_id, user_type, name, phone, email, place, password)
VALUES ('U_1', 'User', 'ABC', '9000000000', 'abc@gmail.com', 'XYZ City', 'ABC@1234');

INSERT INTO cars (
    car_id, brand, model, category, year, price, price_range,
    fuel_type, mileage_kmpl, range_km, transmission, rent_per_day, quantity, stock_status
)
VALUES ('C_1', 'Toyota', 'Corolla', 'Sedan', 2023, 520000, 'Mid-range', 'Petrol', 16.50, NULL, 'Automatic', 5000, 3, 'In Stock');

INSERT INTO transactions (
    txn_id, car_id, user_id, type_of_transaction, txn_date,
    price, days, payment_mode, payment_status, payment_ref
)
VALUES (
    'T_1', 'C_1', 'U_1', 'Purchase', '2026-12-20',
    520000, NULL, 'UPI', 'Paid', 'UPI9876543210'
);
VALUES ('C_1', 'Toyota', 'Corolla', 'Sedan', 2023, 22000, 'Mid-range', 'Petrol', 16.50, NULL, 'Automatic', 85, 3, 'In Stock');
