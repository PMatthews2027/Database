DROP DATABASE IF EXISTS ski_resort;
CREATE DATABASE ski_resort;
USE ski_resort;

CREATE TABLE customer (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    date_of_birth DATE NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(100) UNIQUE
);

CREATE TABLE guardian (
    guardian_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(100)
);

CREATE TABLE customer_guardian (
    customer_id INT NOT NULL,
    guardian_id INT NOT NULL,
    relationship VARCHAR(30) NOT NULL,
    PRIMARY KEY (customer_id, guardian_id),
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
    FOREIGN KEY (guardian_id) REFERENCES guardian(guardian_id)
);

CREATE TABLE insurance_waiver (
    waiver_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL UNIQUE,
    signed_date DATE NOT NULL,
    signed_by_guardian_id INT NULL,
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
    FOREIGN KEY (signed_by_guardian_id) REFERENCES guardian(guardian_id)
);

CREATE TABLE activity (
    activity_id INT AUTO_INCREMENT PRIMARY KEY,
    activity_name VARCHAR(100) NOT NULL UNIQUE,
    description VARCHAR(255)
);

CREATE TABLE pass_type (
    pass_type_id INT AUTO_INCREMENT PRIMARY KEY,
    pass_name VARCHAR(50) NOT NULL,
    age_group ENUM('Adult','Minor') NOT NULL,
    duration_days INT NULL,
    price DECIMAL(10,2) NOT NULL,
    UNIQUE(pass_name, age_group)
);

CREATE TABLE customer_pass (
    customer_pass_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    pass_type_id INT NOT NULL,
    purchase_date DATE NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NULL,
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
    FOREIGN KEY (pass_type_id) REFERENCES pass_type(pass_type_id)
);

CREATE TABLE pass_activity (
    pass_type_id INT NOT NULL,
    activity_id INT NOT NULL,
    PRIMARY KEY (pass_type_id, activity_id),
    FOREIGN KEY (pass_type_id) REFERENCES pass_type(pass_type_id),
    FOREIGN KEY (activity_id) REFERENCES activity(activity_id)
);

CREATE TABLE individual_ticket (
    ticket_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    activity_id INT NOT NULL,
    ticket_date DATE NOT NULL,
    age_group ENUM('Adult','Minor') NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
    FOREIGN KEY (activity_id) REFERENCES activity(activity_id)
);

CREATE TABLE rental_item (
    rental_item_id INT AUTO_INCREMENT PRIMARY KEY,
    item_name VARCHAR(100) NOT NULL UNIQUE,
    quantity_available INT NOT NULL DEFAULT 0
);

CREATE TABLE rental (
    rental_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    rental_item_id INT NOT NULL,
    quantity INT NOT NULL,
    rental_date DATE NOT NULL,
    return_date DATE NULL,
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
    FOREIGN KEY (rental_item_id) REFERENCES rental_item(rental_item_id)
);

CREATE TABLE trail_category (
    trail_category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE trail (
    trail_id INT AUTO_INCREMENT PRIMARY KEY,
    trail_category_id INT NOT NULL,
    trail_name VARCHAR(100) NOT NULL UNIQUE,
    rating ENUM('Easy','Intermediate','Expert') NOT NULL,
    length_miles DECIMAL(6,2) NOT NULL,
    maximum_elevation_ft INT NOT NULL,
    status ENUM('Open','Closed') NOT NULL DEFAULT 'Closed',
    FOREIGN KEY (trail_category_id) REFERENCES trail_category(trail_category_id)
);

INSERT INTO activity (activity_name, description) VALUES
('Rental Shop','Rental shop access'),
('Chair Lift','Chair lift access'),
('Gondolas','Gondola access'),
('Slopes','Ski and snowboard slope access'),
('Ice Skating Rink','Ice skating'),
('Snow-Tubing Park','Snow tubing using provided snow tubes'),
('Ski-School','Ski school'),
('Child Care','Child care'),
('Heated Outdoor Pool','Heated outdoor pool'),
('Hot Tubs','Hot tubs'),
('Sauna','Sauna'),
('Snow-mobile Trails','Snowmobile trails'),
('Backwoods Snow-shoe Trails','Backwoods snowshoe trails'),
('Groomed Cross-country Ski Trails','Groomed cross-country ski trails');

INSERT INTO pass_type
(pass_name, age_group, duration_days, price) VALUES
('Day Pass','Adult',1,250.00),
('Three Day Pass','Adult',3,500.00),
('Season Pass','Adult',NULL,1000.00),
('Day Pass','Minor',1,150.00),
('Three Day Pass','Minor',3,300.00),
('Season Pass','Minor',NULL,600.00);

INSERT INTO pass_activity (pass_type_id, activity_id)
SELECT p.pass_type_id, a.activity_id
FROM pass_type p
CROSS JOIN activity a;

INSERT INTO rental_item (item_name, quantity_available) VALUES
('Skis',50),
('Ski Boots',50),
('Ski Poles',60),
('Snowboards',40),
('Snowboard Boots',40),
('Cross Country Skis',30),
('Snowshoes',30),
('Ice Skates',25),
('Snow Mobiles',10);

INSERT INTO trail_category (category_name) VALUES
('Ski and Snowboard'),
('Cross Country Ski'),
('Snowshoe');

-- Optional checks
SHOW TABLES;

SELECT * FROM pass_type ORDER BY age_group, pass_type_id;

SELECT
    p.pass_name,
    p.age_group,
    a.activity_name
FROM pass_type p
JOIN pass_activity pa ON p.pass_type_id = pa.pass_type_id
JOIN activity a ON pa.activity_id = a.activity_id
ORDER BY p.pass_type_id, a.activity_id;
