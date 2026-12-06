import mysql.connector
from mysql.connector import Error

# Paullenne Matthews
# CSC6302
# Ski Resort Database Script
# 11-28-2026


DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = "YOUR_MYSQL_PASSWORD"
DB_NAME = "ski_resort"


def connect(database=None):
    config = {
        "host": DB_HOST,
        "port": DB_PORT,
        "user": DB_USER,
        "password": DB_PASSWORD
    }
    if database:
        config["database"] = database
    return mysql.connector.connect(**config)


def create_database():
    cnx = connect()
    cur = cnx.cursor()
    cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    cnx.commit()
    cur.close()
    cnx.close()


def create_tables():
    cnx = connect(DB_NAME)
    cur = cnx.cursor()

    statements = [
        """
        CREATE TABLE IF NOT EXISTS customer (
            customer_id INT AUTO_INCREMENT PRIMARY KEY,
            first_name VARCHAR(50) NOT NULL,
            last_name VARCHAR(50) NOT NULL,
            date_of_birth DATE NOT NULL,
            phone VARCHAR(20),
            email VARCHAR(100) UNIQUE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS guardian (
            guardian_id INT AUTO_INCREMENT PRIMARY KEY,
            first_name VARCHAR(50) NOT NULL,
            last_name VARCHAR(50) NOT NULL,
            phone VARCHAR(20),
            email VARCHAR(100)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS customer_guardian (
            customer_id INT NOT NULL,
            guardian_id INT NOT NULL,
            relationship VARCHAR(30) NOT NULL,
            PRIMARY KEY (customer_id, guardian_id),
            FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
            FOREIGN KEY (guardian_id) REFERENCES guardian(guardian_id)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS insurance_waiver (
            waiver_id INT AUTO_INCREMENT PRIMARY KEY,
            customer_id INT NOT NULL UNIQUE,
            signed_date DATE NOT NULL,
            signed_by_guardian_id INT NULL,
            FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
            FOREIGN KEY (signed_by_guardian_id) REFERENCES guardian(guardian_id)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS activity (
            activity_id INT AUTO_INCREMENT PRIMARY KEY,
            activity_name VARCHAR(100) NOT NULL UNIQUE,
            description VARCHAR(255)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS pass_type (
            pass_type_id INT AUTO_INCREMENT PRIMARY KEY,
            pass_name VARCHAR(50) NOT NULL,
            duration_days INT NOT NULL,
            age_group ENUM('Adult', 'Minor') NOT NULL,
            price DECIMAL(10,2) NOT NULL,
            UNIQUE(pass_name, age_group)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS customer_pass (
            customer_pass_id INT AUTO_INCREMENT PRIMARY KEY,
            customer_id INT NOT NULL,
            pass_type_id INT NOT NULL,
            purchase_date DATE NOT NULL,
            start_date DATE NOT NULL,
            end_date DATE NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
            FOREIGN KEY (pass_type_id) REFERENCES pass_type(pass_type_id)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS pass_activity (
            pass_type_id INT NOT NULL,
            activity_id INT NOT NULL,
            PRIMARY KEY (pass_type_id, activity_id),
            FOREIGN KEY (pass_type_id) REFERENCES pass_type(pass_type_id),
            FOREIGN KEY (activity_id) REFERENCES activity(activity_id)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS individual_ticket (
            ticket_id INT AUTO_INCREMENT PRIMARY KEY,
            customer_id INT NOT NULL,
            activity_id INT NOT NULL,
            ticket_date DATE NOT NULL,
            age_group ENUM('Adult', 'Minor') NOT NULL,
            price DECIMAL(10,2) NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
            FOREIGN KEY (activity_id) REFERENCES activity(activity_id)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS rental_item (
            rental_item_id INT AUTO_INCREMENT PRIMARY KEY,
            item_name VARCHAR(100) NOT NULL UNIQUE,
            quantity_available INT NOT NULL DEFAULT 0
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS rental (
            rental_id INT AUTO_INCREMENT PRIMARY KEY,
            customer_id INT NOT NULL,
            rental_item_id INT NOT NULL,
            quantity INT NOT NULL,
            rental_date DATE NOT NULL,
            return_date DATE,
            FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
            FOREIGN KEY (rental_item_id) REFERENCES rental_item(rental_item_id)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS trail_category (
            trail_category_id INT AUTO_INCREMENT PRIMARY KEY,
            category_name VARCHAR(50) NOT NULL UNIQUE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS trail (
            trail_id INT AUTO_INCREMENT PRIMARY KEY,
            trail_category_id INT NOT NULL,
            trail_name VARCHAR(100) NOT NULL UNIQUE,
            rating ENUM('Easy', 'Intermediate', 'Expert') NOT NULL,
            length_miles DECIMAL(6,2) NOT NULL,
            maximum_elevation_ft INT NOT NULL,
            status ENUM('Open', 'Closed') NOT NULL DEFAULT 'Closed',
            FOREIGN KEY (trail_category_id)
                REFERENCES trail_category(trail_category_id)
        )
        """
    ]

    try:
        for sql in statements:
            cur.execute(sql)
        cnx.commit()
    finally:
        cur.close()
        cnx.close()


def insert_sample_data():
    cnx = connect(DB_NAME)
    cur = cnx.cursor()

    try:
        # Clear existing data so this program can be rerun.
        cur.execute("SET FOREIGN_KEY_CHECKS = 0")
        for table in [
            "rental", "rental_item", "individual_ticket",
            "customer_pass", "pass_activity", "pass_type",
            "insurance_waiver", "customer_guardian", "guardian",
            "trail", "trail_category", "activity", "customer"
        ]:
            cur.execute(f"TRUNCATE TABLE {table}")
        cur.execute("SET FOREIGN_KEY_CHECKS = 1")

        cur.execute("""
            INSERT INTO customer
            (first_name, last_name, date_of_birth, phone, email)
            VALUES
            ('James','Carter','1988-04-12','555-1001','james.carter@example.com'),
            ('Maria','Lopez','1995-09-21','555-1002','maria.lopez@example.com'),
            ('David','Kim','2004-01-15','555-1003','david.kim@example.com'),
            ('Emily','Johnson','2012-06-18','555-1004','emily.johnson@example.com'),
            ('Noah','Williams','2015-02-11','555-1005','noah.williams@example.com'),
            ('Sophia','Brown','1990-12-03','555-1006','sophia.brown@example.com'),
            ('Lucas','Garcia','2010-08-25','555-1007','lucas.garcia@example.com'),
            ('Olivia','Davis','1985-07-30','555-1008','olivia.davis@example.com')
        """)

        cur.execute("""
            INSERT INTO guardian
            (first_name, last_name, phone, email)
            VALUES
            ('Robert','Johnson','555-2001','robert.johnson@example.com'),
            ('Amanda','Williams','555-2002','amanda.williams@example.com'),
            ('Daniel','Garcia','555-2003','daniel.garcia@example.com')
        """)

        cur.execute("""
            INSERT INTO customer_guardian
            (customer_id, guardian_id, relationship)
            VALUES
            (4,1,'Parent'), (5,2,'Parent'), (7,3,'Parent')
        """)

        cur.execute("""
            INSERT INTO insurance_waiver
            (customer_id, signed_date, signed_by_guardian_id)
            VALUES
            (1,'2026-12-01',NULL),
            (2,'2026-12-01',NULL),
            (3,'2026-12-01',NULL),
            (4,'2026-12-01',1),
            (5,'2026-12-01',2),
            (6,'2026-12-01',NULL),
            (7,'2026-12-01',3),
            (8,'2026-12-01',NULL)
        """)

        cur.execute("""
            INSERT INTO activity (activity_name, description)
            VALUES
            ('Rental Shop','Equipment rental services'),
            ('Chair Lift','Chair lift access'),
            ('Gondolas','Gondola access'),
            ('Slopes','Ski and snowboard slope access'),
            ('Ice Skating Rink','Ice skating'),
            ('Snow-Tubing Park','Snow tubing using provided tubes'),
            ('Ski-School','Ski instruction and lessons'),
            ('Child Care','Child care services'),
            ('Heated Pool','Heated outdoor pool access'),
            ('Hot Tubs','Hot tub access'),
            ('Sauna','Sauna access'),
            ('Snow-mobile Trails','Snowmobile trail access'),
            ('Backwoods Snow-shoe Trails','Backwoods snowshoe trails'),
            ('Groomed Cross-country Ski Trails','Cross-country ski trails')
        """)

        cur.execute("""
            INSERT INTO pass_type
            (pass_name, duration_days, age_group, price)
            VALUES
            ('Day Pass',1,'Adult',250.00),
            ('Three Day Pass',3,'Adult',500.00),
            ('Season Pass',120,'Adult',1000.00),
            ('Day Pass',1,'Minor',150.00),
            ('Three Day Pass',3,'Minor',300.00),
            ('Season Pass',120,'Minor',600.00)
        """)

        cur.execute("""
            INSERT INTO customer_pass
            (customer_id, pass_type_id, purchase_date, start_date, end_date)
            VALUES
            (1,1,'2026-12-01','2026-12-01','2026-12-01'),
            (2,2,'2026-12-01','2026-12-01','2026-12-03'),
            (3,3,'2026-12-01','2026-12-01','2027-03-30'),
            (4,4,'2026-12-01','2026-12-01','2026-12-01'),
            (5,5,'2026-12-01','2026-12-01','2026-12-03'),
            (6,6,'2026-12-01','2026-12-01','2027-03-30')
        """)

        cur.execute("""
            INSERT INTO pass_activity (pass_type_id, activity_id)
            SELECT p.pass_type_id, a.activity_id
            FROM pass_type p CROSS JOIN activity a
        """)

        cur.execute("""
            INSERT INTO individual_ticket
            (customer_id, activity_id, ticket_date, age_group, price)
            VALUES
            (1,5,'2026-12-02','Adult',25.00),
            (2,6,'2026-12-02','Adult',25.00),
            (4,5,'2026-12-02','Minor',15.00),
            (5,6,'2026-12-03','Minor',15.00),
            (7,12,'2026-12-04','Minor',15.00),
            (8,14,'2026-12-04','Adult',25.00)
        """)

        cur.execute("""
            INSERT INTO rental_item (item_name, quantity_available)
            VALUES
            ('Skis',50), ('Ski Boots',50), ('Ski Poles',60),
            ('Snowboards',40), ('Snowboard Boots',40),
            ('Cross Country Skis',30), ('Snowshoes',30),
            ('Ice Skates',25), ('Snow Mobiles',10)
        """)

        cur.execute("""
            INSERT INTO rental
            (customer_id, rental_item_id, quantity, rental_date, return_date)
            VALUES
            (1,1,1,'2026-12-02',NULL),
            (1,2,1,'2026-12-02',NULL),
            (2,4,1,'2026-12-02','2026-12-02'),
            (4,8,1,'2026-12-02','2026-12-02'),
            (6,6,1,'2026-12-03',NULL),
            (8,9,1,'2026-12-04',NULL)
        """)

        cur.execute("""
            INSERT INTO trail_category (category_name)
            VALUES
            ('Ski and Snowboard'),
            ('Cross Country Ski'),
            ('Snowshoe')
        """)

        cur.execute("""
            INSERT INTO trail
            (trail_category_id, trail_name, rating,
             length_miles, maximum_elevation_ft, status)
            VALUES
            (1,'Mountain View','Easy',1.20,6200,'Open'),
            (1,'Pine Ridge','Intermediate',2.80,7100,'Open'),
            (1,'Black Diamond','Expert',3.40,8200,'Closed'),
            (1,'Summit Run','Expert',4.10,8600,'Open'),
            (2,'Meadow Loop','Easy',2.00,5800,'Open'),
            (2,'Aspen Cross Country','Intermediate',4.50,6400,'Open'),
            (2,'North Ridge Nordic','Expert',6.20,7000,'Closed'),
            (3,'Forest Snowshoe','Easy',1.80,5900,'Open'),
            (3,'Backwoods Trail','Intermediate',3.70,6500,'Open'),
            (3,'Mountain Snowshoe','Expert',5.00,7600,'Closed')
        """)

        cnx.commit()
    finally:
        cur.close()
        cnx.close()


def verify_database():
    cnx = connect(DB_NAME)
    cur = cnx.cursor()

    tables = [
        "customer", "guardian", "customer_guardian",
        "insurance_waiver", "activity", "pass_type",
        "customer_pass", "pass_activity", "individual_ticket",
        "rental_item", "rental", "trail_category", "trail"
    ]

    print("\nDatabase verification:")
    for table in tables:
        cur.execute(f"SELECT COUNT(*) FROM {table}")
        print(f"{table}: {cur.fetchone()[0]} rows")

    cur.execute("""
        SELECT c.first_name, c.last_name, p.pass_name,
               p.age_group, p.price
        FROM customer c
        JOIN customer_pass cp ON c.customer_id = cp.customer_id
        JOIN pass_type p ON cp.pass_type_id = p.pass_type_id
        ORDER BY c.customer_id
    """)

    print("\nCustomer passes:")
    for row in cur.fetchall():
        print(
            f"{row[0]} {row[1]} - {row[2]} - "
            f"{row[3]} - ${row[4]:.2f}"
        )

    cur.close()
    cnx.close()


def main():
    print("CSC6302 Module 5 - Ski Resort Database")
    print("--------------------------------------")
    create_database()
    create_tables()
    insert_sample_data()
    verify_database()
    print("\nDatabase setup complete.")


if __name__ == "__main__":
    try:
        main()
    except Error as exc:
        print("\nMySQL error:", exc)
        print("Check MySQL is running and update DB_PASSWORD.")
