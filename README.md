# The Garage
A Python-MySQL car dealership and rental application allowing users to search, filter, purchase, or rent cars, with an admin interface to manage tables.

## Features

### User Features
- **Sign-up and login:** Ensures that a unique email, a unique phone number and a strong password are entered. After login, user is directed to user or admin interface based on the user type of the logged-in user.
- **Search and Filters:** Allows users to search for a car in the cars table and filter cars on various criteria, which are price range, category (type of car), fuel type, transmission and stock status. It also allows users to order petrol and diesel cars based on mileage and electric cars based on range.
- **Buy/Rent:** Allows user to buy a car or rent a car for a required number of days, unless the car is out of stock.
- **Transaction History:** Allows users to view their past transactions.
  
### Admin Features
- **Users Management:** Allows admin to view details of all registered users and update the details of these users.
- **Car Records Management:** Allows admin to view details of all cars in the cars table, add new cars, update the details of cars, and change the quantity of cars.
- **Transactions Management:** Allows admin to view all transactions and change the transaction status of cash transactions from pending to paid.

## Project Structure 

- `the_garage.py`: Contains the Python commands to connect to `the_garage` MySQL database and run the Python program. 
- `commands.sql`: Contains the MySQL commands required to create `the_garage` database, its tables and sample records.
- `requirements.txt`: Contains the dependencies to run the Python program (`mysql-connector-python`).
- `screenshots/`: Contains screenshots of login, searching, filtering, receipt and changing payment status. 
- `README.md`: Project documentation

## SQL Tables
- **Users Table:** Contains user id, user type, name, phone no., email, place and password of each user.
- **Cars Table:** Contains car id, brand, model, category, year, price, price range, fuel type, mileage, range, transmission, rent (per day), quantity and stock status of each car.
- **Transactions Table:** Contains transaction id, type, transaction date, amount, number of days (for rent), payment mode, payment status and payment reference of each transaction as well as car id and user id for each transaction. Here car id and user id are foreign keys connecting transactions table to cars table and users table respectively.
  
## Setup & Installation
1. **Create database and tables:** Run the commands in `commands.sql` in MySQL.
2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the Python application:** Update host, user, password, and database in `the_garage.py` to match your local MySQL setup and then run `the_garage.py`.
   ```bash
   python the_garage.py
   ```
