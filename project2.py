import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",        
    password=""
)
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS airport_dropshipping")
cursor.execute("USE airport_dropshipping")
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    contact VARCHAR(15),
    email VARCHAR(100)
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS flights (
    flight_id INT AUTO_INCREMENT PRIMARY KEY,
    flight_no VARCHAR(20),
    destination VARCHAR(100),
    departure_time VARCHAR(50)
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS shipments (
    shipment_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    flight_id INT,
    package_weight FLOAT,
    destination VARCHAR(100),
    status VARCHAR(50),
    booking_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE CASCADE,
    FOREIGN KEY (flight_id) REFERENCES flights(flight_id) ON DELETE CASCADE
)
""")
conn.commit()

def create_shipment():
    print("\n--- Create New Shipment ---")
    customer_id = int(input("Enter Customer ID: "))
    flight_id = int(input("Enter Flight ID: "))
    package_weight = float(input("Enter Package Weight (kg): "))
    destination = input("Enter Destination: ")
    status = input("Enter Shipment Status (Pending/Delivered/In Transit): ")
    booking_date = input("Enter Booking Date (YYYY-MM-DD): ")

    query = """INSERT INTO shipments (customer_id, flight_id, package_weight, destination, status, booking_date)
               VALUES (%s, %s, %s, %s, %s, %s)"""
    values = (customer_id, flight_id, package_weight, destination, status, booking_date)
    cursor.execute(query, values)
    conn.commit()
    print("Shipment record added successfully.")
def read_shipments():
    print("\n--- All Shipment Records ---")
    cursor.execute("""
        SELECT s.shipment_id, c.name, f.flight_no, s.package_weight, s.destination, s.status, s.booking_date
        FROM shipments s
        JOIN customers c ON s.customer_id = c.customer_id
        JOIN flights f ON s.flight_id = f.flight_id
    """)
    rows = cursor.fetchall()

    if not rows:
        print("No shipments found.")
    else:
        for row in rows:
            print(f"""
Shipment ID: {row[0]}
Customer Name: {row[1]}
Flight No: {row[2]}
Weight: {row[3]} kg
Destination: {row[4]}
Status: {row[5]}
Booking Date: {row[6]}
-------------------------------------""")
def update_shipment():
    print("\n--- Update Shipment ---")
    shipment_id = int(input("Enter Shipment ID to update: "))
    new_status = input("Enter new status (Pending/Delivered/In Transit): ")

    query = "UPDATE shipments SET status=%s WHERE shipment_id=%s"
    cursor.execute(query, (new_status, shipment_id))
    conn.commit()
    print("Shipment updated successfully.")
def delete_shipment():
    print("\n--- Delete Shipment ---")
    shipment_id = int(input("Enter Shipment ID to delete: "))

    query = "DELETE FROM shipments WHERE shipment_id=%s"
    cursor.execute(query, (shipment_id,))
    conn.commit()
    print("Shipment deleted successfully.")
def add_customer():
    print("\n--- Add New Customer ---")
    name = input("Enter Customer Name: ")
    contact = input("Enter Contact Number: ")
    email = input("Enter Email: ")
    query = "INSERT INTO customers (name, contact, email) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, contact, email))
    conn.commit()
    print("Customer added successfully.")
def add_flight():
    print("\n--- Add New Flight ---")
    flight_no = input("Enter Flight Number: ")
    destination = input("Enter Destination: ")
    departure_time = input("Enter Departure Time: ")

    query = "INSERT INTO flights (flight_no, destination, departure_time) VALUES (%s, %s, %s)"
    cursor.execute(query, (flight_no, destination, departure_time))
    conn.commit()
    print("Flight added successfully.")
def view_customers():
    print("\n--- All Customers ---")
    cursor.execute("SELECT * FROM customers")
    rows = cursor.fetchall()
    if not rows:
        print("No customers found.")
    else:
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Contact: {row[2]}, Email: {row[3]}")
def view_flights():
    print("\n--- All Flights ---")
    cursor.execute("SELECT * FROM flights")
    rows = cursor.fetchall()
    if not rows:
        print("No flights found.")
    else:
        for row in rows:
            print(f"ID: {row[0]}, Flight No: {row[1]}, Destination: {row[2]}, Departure Time: {row[3]}")
def main():
    while True:
        print("\n========== AIRPORT DROP SHIPPING MANAGEMENT SYSTEM ==========")
        print("1. Add Customer")
        print("2. Add Flight")
        print("3. Create Shipment")
        print("4. View Shipments")
        print("5. Update Shipment Status")
        print("6. Delete Shipment")
        print("7. View Customers")
        print("8. View Flights")
        print("9. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_customer()
        elif choice == '2':
            add_flight()
        elif choice == '3':
            create_shipment()
        elif choice == '4':
            read_shipments()
        elif choice == '5':
            update_shipment()
        elif choice == '6':
            delete_shipment()
        elif choice == '7':
            view_customers()
        elif choice == '8':
            view_flights()
        elif choice == '9':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

    cursor.close()
    conn.close()
if __name__ == "__main__":
    main()
